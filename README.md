# DEEMERGE AI Ops Agent for Odoo (`deemerge_mcp_connector`)

Connect **Slack, Microsoft Teams, Gmail, Outlook, and WhatsApp** threads to **any Odoo modules you already have installed** — with **zero forced extra Odoo apps** (`depends: ["base"]`).

- **Auto-adapts to your installed Odoo apps:** Works with whatever you already run — CRM, Sales, Purchase, Inventory, Accounting & Invoicing, Manufacturing, Project, Helpdesk, Contacts, or custom models.
- **Try zero-login live Odoo sandbox:** https://www.deemerge.ai/demo?industry=ecommerce&tools=outlook,slack,odoo
- **Odoo Implementation Partners:** https://www.deemerge.ai/partners

## Governance & Safety
- **Zero Forced Installs:** Depends strictly on Odoo `base` and dynamically discovers installed modules via `ir.module.module` + optional admin model allowlist.
- **Start Read-Only:** Look up records across installed Odoo apps without write access.
- **Draft-Only Approval Gate:** Every Odoo write runs strictly after human review and creates drafts — nothing is auto-confirmed or sent automatically.
- **License:** LGPL-3
