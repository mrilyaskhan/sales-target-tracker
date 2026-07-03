# Sales Target & Quota Tracker — Odoo 18 Module

A custom Odoo module that lets managers set **monthly or quarterly revenue
targets per salesperson** and automatically tracks achievement in real time
against confirmed Sales Orders.

![Sales Target Tracker Screenshot](static/description/screenshot.png)

## 🚀 Features

- Per-salesperson targets with period (Monthly / Quarterly / Custom)
- **Actual sales auto-computed** from confirmed Sale Orders in the period
- **Achievement %** computed live — color-coded On Track / At Risk / Achieved
- Bar chart: **Target vs Actual** per salesperson
- **Achieved notification**: salesperson gets congratulated at 100%
- **Mid-period alert**: manager notified if achievement < 40% at mid-period
- Smart filters: Achieved / At Risk / This Month
- Group by: Salesperson / Month

## 🧩 Why this module?

Odoo has no built-in sales quota or target system. Managers use Excel
sheets — disconnected from actual order data. This module links targets
directly to confirmed Sale Orders, giving live, accurate progress tracking
without any manual data entry.

## ⚙️ Installation

```bash
cp -r sales_target_tracker /path/to/odoo/addons/
# Odoo > Apps > Update Apps List > Install
# Sales > Sales Targets > Create targets
```

## 🛠 Tech Stack

- Odoo 18 (Python, ORM, QWeb/XML views)
- `sale_management` as base dependency
- Computed fields, graph views, `ir.cron` for alerts

## 📁 Module Structure

```
sales_target_tracker/
├── __init__.py
├── __manifest__.py
├── data/
│   └── sales_target_cron.xml
├── models/
│   ├── __init__.py
│   └── sales_target.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── sales_target_views.xml
    └── sales_target_menus.xml
```

## 👤 Author

**Ilyas Khan** — Odoo & Python Developer (4+ years experience)
Available for freelance Odoo customization, ERP integrations & automation.

## 📄 License

LGPL-3
