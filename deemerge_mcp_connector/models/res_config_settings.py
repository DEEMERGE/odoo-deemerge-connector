# -*- coding: utf-8 -*-
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    deemerge_workspace_id = fields.Char(
        string="DEEMERGE Workspace ID",
        config_parameter="deemerge_mcp_connector.workspace_id",
        help="Your DEEMERGE workspace identifier from https://app.deemerge.ai/settings/integrations",
    )
    deemerge_permission_mode = fields.Selection(
        selection=[
            ("read_only", "Read-Only (Lookup Stock & Orders Only)"),
            ("draft_on_approval", "Approve-to-Execute (Create Draft POs/SOs Only After Human Approval)"),
        ],
        string="DEEMERGE Agent Permission Mode",
        default="read_only",
        config_parameter="deemerge_mcp_connector.permission_mode",
        help="Start Read-Only, then enable Draft creation after human review. DEEMERGE never auto-confirms orders.",
    )
    deemerge_mcp_endpoint = fields.Char(
        string="DEEMERGE MCP Endpoint URL",
        default="https://www.deemerge.ai/mcp",
        config_parameter="deemerge_mcp_connector.mcp_endpoint",
        help="Model Context Protocol endpoint used by DEEMERGE human-approved agents.",
    )
