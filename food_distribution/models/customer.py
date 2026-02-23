from odoo import api, fields, models

class ResPartner (models.Model):
    _inherit = "res.partner"

    customer_type = fields.Selection([
        ('retail', 'Retail'),
        ('wholesale', 'Wholesale'),
    ], string='Customer Type', default='retail')