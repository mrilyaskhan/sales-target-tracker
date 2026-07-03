# -*- coding: utf-8 -*-
{
    'name': 'Sales Target & Quota Tracker',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Set monthly/quarterly sales targets per salesperson and track achievement in real time',
    'description': """
Sales Target & Quota Tracker
==============================
Set revenue targets per salesperson per period and automatically track
achievement against confirmed sales orders in real time.

Features
--------
* Sales Target model: salesperson + period (month/quarter) + target amount
* Actual sales auto-computed from confirmed Sale Orders in the period
* Achievement % computed and color-coded (On Track / At Risk / Achieved)
* Manager dashboard: all salesperson targets vs actuals in one view
* My Target widget: each salesperson sees their own progress
* Automatic notification when a salesperson hits 100% of their target
* Low achievement alert (cron): notify manager if < X% achieved by mid-period
* Period filters: current month, current quarter, custom range
    """,
    'author': 'Ilyas Khan',
    'website': 'https://github.com/',
    'license': 'LGPL-3',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'data/sales_target_cron.xml',
        'views/sales_target_views.xml',
        'views/sales_target_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
