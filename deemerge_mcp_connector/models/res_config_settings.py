# -*- coding: utf-8 -*-
from odoo import api, fields, models

# Standard Odoo functional apps surfaced when already installed — zero forced dependencies.
KNOWN_ODOO_APP_MODULES = [
    ("crm", "CRM (crm.lead)"),
    ("sale_management", "Sales (sale.order)"),
    ("purchase", "Purchase (purchase.order)"),
    ("stock", "Inventory (stock.picking / stock.quant)"),
    ("account", "Accounting & Invoicing (account.move)"),
    ("mrp", "Manufacturing (mrp.production)"),
    ("project", "Project (project.task)"),
    ("helpdesk", "Helpdesk (helpdesk.ticket)"),
    ("contacts", "Contacts (res.partner)"),
    ("mail", "Discuss & Chatter (mail.message)"),
]


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    deemerge_workspace_id = fields.Char(
        string="DEEMERGE Workspace ID",
        config_parameter="deemerge_mcp_connector.workspace_id",
        help="Your DEEMERGE workspace identifier from https://app.deemerge.ai/settings/integrations",
    )
    deemerge_permission_mode = fields.Selection(
        selection=[
            ("read_only", "Read-Only (Lookup Records Across Installed Odoo Apps Only)"),
            ("draft_on_approval", "Approve-to-Execute (Create Drafts Only After Human Approval)"),
        ],
        string="DEEMERGE Agent Permission Mode",
        default="read_only",
        config_parameter="deemerge_mcp_connector.permission_mode",
        help="Start Read-Only, then enable Draft creation after human review. DEEMERGE never auto-confirms records.",
    )
    deemerge_mcp_endpoint = fields.Char(
        string="DEEMERGE MCP Endpoint URL",
        default="https://www.deemerge.ai/mcp",
        config_parameter="deemerge_mcp_connector.mcp_endpoint",
        help="Model Context Protocol endpoint used by DEEMERGE human-approved agents.",
    )
    deemerge_allowed_models = fields.Char(
        string="Allowed Odoo Models (Optional Filter)",
        config_parameter="deemerge_mcp_connector.allowed_models",
        help="Leave blank to auto-adapt to every Odoo app you already have installed, or specify comma-separated model names (e.g. crm.lead,sale.order,purchase.order,account.move,project.task).",
    )
    deemerge_installed_modules = fields.Text(
        string="Auto-Detected Installed Odoo Apps",
        compute="_compute_deemerge_installed_modules",
        readonly=True,
        help="Automatically discovered from your database with zero extra Odoo modules required.",
    )

    @api.depends("deemerge_workspace_id")
    def _compute_deemerge_installed_modules(self):
        installed_names = set(
            self.env["ir.module.module"]
            .sudo()
            .search([("state", "=", "installed"), ("name", "in", [m[0] for m in KNOWN_ODOO_APP_MODULES])])
            .mapped("name")
        )
        detected = [label for mod, label in KNOWN_ODOO_APP_MODULES if mod in installed_names]
        summary = ", ".join(detected) if detected else "Base Odoo (res.partner & custom models)"
        for rec in self:
            rec.deemerge_installed_modules = summary

    @api.model
    def get_deemerge_installed_capabilities(self):
        """Return dynamically discovered installed Odoo apps and admin scope settings for MCP/RPC."""
        icp = self.env["ir.config_parameter"].sudo()
        installed = (
            self.env["ir.module.module"]
            .sudo()
            .search([("state", "=", "installed"), ("application", "=", True)])
            .mapped("name")
        )
        raw_allow = (icp.get_param("deemerge_mcp_connector.allowed_models") or "").strip()
        allowed_models = [m.strip() for m in raw_allow.split(",") if m.strip()] if raw_allow else []
        return {
            "workspace_id": icp.get_param("deemerge_mcp_connector.workspace_id") or "",
            "permission_mode": icp.get_param("deemerge_mcp_connector.permission_mode") or "read_only",
            "mcp_endpoint": icp.get_param("deemerge_mcp_connector.mcp_endpoint") or "https://www.deemerge.ai/mcp",
            "installed_apps": sorted(set(installed)),
            "allowed_models": allowed_models,
        }
