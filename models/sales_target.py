# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from dateutil.relativedelta import relativedelta


class SalesTarget(models.Model):
    _name = 'sales.target'
    _description = 'Sales Target'
    _order = 'date_from desc, user_id'

    name = fields.Char(string='Reference', compute='_compute_name', store=True)
    user_id = fields.Many2one('res.users', string='Salesperson', required=True)
    period_type = fields.Selection(
        [('monthly', 'Monthly'), ('quarterly', 'Quarterly'), ('custom', 'Custom')],
        string='Period', required=True, default='monthly',
    )
    date_from = fields.Date(string='From', required=True)
    date_to = fields.Date(string='To', required=True)
    target_amount = fields.Float(string='Target Amount', required=True)
    actual_amount = fields.Float(
        string='Actual Sales', compute='_compute_actual_amount', store=True,
    )
    achievement_pct = fields.Float(
        string='Achievement %', compute='_compute_actual_amount', store=True,
    )
    achievement_status = fields.Selection(
        [('achieved', 'Achieved'), ('on_track', 'On Track'), ('at_risk', 'At Risk')],
        string='Status', compute='_compute_actual_amount', store=True,
    )
    currency_id = fields.Many2one(
        'res.currency', default=lambda self: self.env.company.currency_id,
    )
    notified_achieved = fields.Boolean(default=False, copy=False)

    @api.depends('user_id', 'date_from', 'period_type')
    def _compute_name(self):
        for rec in self:
            if rec.user_id and rec.date_from:
                rec.name = '%s — %s' % (rec.user_id.name, rec.date_from.strftime('%b %Y'))
            else:
                rec.name = _('New Target')

    @api.depends('user_id', 'date_from', 'date_to', 'target_amount')
    def _compute_actual_amount(self):
        SaleOrder = self.env['sale.order']
        for rec in self:
            if not rec.user_id or not rec.date_from or not rec.date_to:
                rec.actual_amount = 0.0
                rec.achievement_pct = 0.0
                rec.achievement_status = 'at_risk'
                continue
            orders = SaleOrder.search([
                ('user_id', '=', rec.user_id.id),
                ('state', 'in', ('sale', 'done')),
                ('date_order', '>=', rec.date_from),
                ('date_order', '<=', rec.date_to),
            ])
            actual = sum(orders.mapped('amount_total'))
            rec.actual_amount = actual
            pct = (actual / rec.target_amount * 100) if rec.target_amount else 0.0
            rec.achievement_pct = pct
            if pct >= 100:
                rec.achievement_status = 'achieved'
            elif pct >= 70:
                rec.achievement_status = 'on_track'
            else:
                rec.achievement_status = 'at_risk'

    @api.model
    def _cron_check_targets(self):
        today = fields.Date.context_today(self)
        targets = self.search([
            ('date_from', '<=', today),
            ('date_to', '>=', today),
        ])
        for target in targets:
            # Notify on 100% achievement (once)
            if target.achievement_pct >= 100 and not target.notified_achieved:
                target.message_post(
                    body=_("🎉 %s has achieved their sales target (%s%%)!") % (
                        target.user_id.name, round(target.achievement_pct, 1)
                    ),
                    partner_ids=[target.user_id.partner_id.id],
                )
                target.notified_achieved = True

            # Mid-period low achievement alert to manager
            period_days = (target.date_to - target.date_from).days
            days_elapsed = (today - target.date_from).days
            if period_days and days_elapsed >= period_days / 2:
                if target.achievement_pct < 40:
                    managers = self.env.ref('sales_team.group_sale_manager').users
                    for mgr in managers:
                        target.message_post(
                            body=_("⚠️ Mid-period alert: %s has only achieved %.1f%% of their target.") % (
                                target.user_id.name, target.achievement_pct
                            ),
                            partner_ids=[mgr.partner_id.id],
                        )
