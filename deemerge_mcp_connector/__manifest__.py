# -*- coding: utf-8 -*-
{
    "name": "DEEMERGE AI Ops Agent (MCP Connector)",
    "version": "17.0.1.1.0",
    "category": "Productivity",
    "summary": "Connect Slack, Teams, Gmail, Outlook & WhatsApp threads to any installed Odoo app (CRM, Sales, Purchase, Accounting, Inventory, Project, Helpdesk) with human-approved drafts.",
    "description": """
DEEMERGE AI Ops Agent (MCP Connector)
=====================================
Works with any Odoo modules you already have installed — depends only on Odoo base (zero extra modules forced):
- Dynamically detects your installed Odoo apps (CRM, Sales, Purchase, Inventory, Accounting, Manufacturing, Project, Helpdesk, Contacts, and custom models).
- Optional admin model allowlist + per-app Read-Only vs. Approve-to-Execute permission mode.
- Surfaces buried requests, quotes, invoices, escalations, and silent owners across Slack, Microsoft Teams, Gmail, Outlook, and WhatsApp.
- Prepares Odoo drafts strictly after human approval — nothing is created, confirmed, or sent automatically.

Try the zero-login interactive Odoo sandbox: https://www.deemerge.ai/demo?industry=ecommerce&tools=outlook,slack,odoo
Partner program for Odoo integrators: https://www.deemerge.ai/partners
""",
    "author": "DEEMERGE",
    "website": "https://www.deemerge.ai/for/ecommerce-supply",
    "support": "support@deemerge.ai",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "views/res_config_settings_views.xml",
    ],
    "images": ["static/description/banner.png"],
    "installable": True,
    "application": False,
    "auto_install": False,
    "price": 0.0,
    "currency": "USD",
}
