# -*- coding: utf-8 -*-
{
    "name": "DEEMERGE AI Ops Agent (MCP Connector)",
    "version": "17.0.1.0.0",
    "category": "Productivity",
    "summary": "Surface supplier quotes, stockout risks & PO confirmations from Outlook, Gmail, Slack, Teams & WhatsApp and draft approved orders in Odoo.",
    "description": """
DEEMERGE AI Ops Agent (MCP Connector)
=====================================
Connect your Outlook, Gmail, Slack, Microsoft Teams, and WhatsApp threads to Odoo with strict human-in-the-loop approval:
- Detects unraised Purchase Orders, supplier price confirmations, stockout cutoffs, and wholesale quotes.
- Drafts Purchase Orders and Sale Orders in Odoo strictly in draft state (state='draft') via MCP.
- Nothing is created, confirmed, or sent without explicit human approval.

Try the zero-login interactive Odoo sandbox: https://www.deemerge.ai/demo?industry=ecommerce&tools=outlook,slack,odoo
Partner program for Odoo integrators: https://www.deemerge.ai/partners
""",
    "author": "DEEMERGE",
    "website": "https://www.deemerge.ai/for/ecommerce-supply",
    "support": "support@deemerge.ai",
    "license": "LGPL-3",
    "depends": ["base", "purchase", "sale_management", "stock"],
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
