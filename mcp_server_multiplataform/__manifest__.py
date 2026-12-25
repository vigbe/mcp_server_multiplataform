# Part of MCP Server Multiplataform. See LICENSE file for full copyright and licensing details.
{
    "name": "MCP Server Multiplataform",
    "summary": "Scoped, audited MCP access to every installed module and to the invoice lifecycle",
    "description": """
MCP Server Multiplataform
=========================

Lets any AI client or AI manager operate every installed Odoo module (standard,
Enterprise or custom) and run the invoice lifecycle: review, issue, send, register
payments and credit notes, with e-invoicing per country.

Each module can describe itself to the AI with a ``static/description/mcp.json``
file; modules without it are still operable through automatic discovery.

Works on Odoo 18, 19 and 20, Community and Enterprise.
    """,
    "author": "Victor Bastías Escobar",
    "website": "https://vicbas.com",
    "category": "Tools",
    "version": "19.0.1.0.0",
    "depends": ["base"],
    "data": [
        "security/security.xml",
        "data/mcp_scopes.xml",
        "views/mcp_views.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
    "license": "LGPL-3",
}
