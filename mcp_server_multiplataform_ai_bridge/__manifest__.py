# Part of MCP Server Multiplataform. See LICENSE file for full copyright and licensing details.
{
    "name": "MCP Server Multiplataform - AI MCP Bridge",
    "summary": "Bridge linking MCP Multiplataform actions to Odoo 20 Enterprise ai_mcp",
    "description": """
MCP Multiplataform - Odoo 20 Enterprise ai_mcp Bridge
=====================================================

This bridge module automatically activates when both ``mcp_server_multiplataform``
and Odoo 20 Enterprise's official ``ai_mcp`` module are installed.

It exposes MCP Multiplataform business actions as MCP tools directly to Odoo's native
``/mcp`` endpoint by registering them as ``ir.actions.server`` with ``use_in_mcp = True``.

Security:
Each bridge action explicitly verifies user permissions and ACLs, ensuring that
even though ``ai_mcp`` runs tools with ``sudo()``, calls are strictly bounded to the
actual caller's rights and policy.
    """,
    "author": "Victor Bastías Escobar",
    "website": "https://vicbas.com",
    "category": "Tools",
    "version": "20.0.1.0.0",
    "depends": ["mcp_server_multiplataform", "ai_mcp"],
    "data": [
        "data/ai_tool_data.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": True,
    "license": "LGPL-3",
}
