from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Product(models.Model):
    _inherit = "product.template"


    food_type = fields.Selection([
        ('rice', 'Rice'),
        ('oil', 'Oil'),
        ('sugar', 'Sugar'),
        ('pasta', 'Pasta'),
        ('other', 'Other'),
    ], string='Food Type')

    expiry_date = fields.Date(string='Expiry Date')
    reorder_level = fields.Float(string='Reorder Level', default=10)

    @api.constrains('expiry_date')
    def _check_expiry_date(self):
        for rec in self:
            if rec.expiry_date and rec.expiry_date < fields.Date.today():
                raise ValidationError('Expiry date cannot be in the past!')

    # @api.model_create_multi  # vals is dict
    # def create(self, vals):
    #     rec = super().create(vals)
    #     if rec.ref == 'New':
    #         rec.ref = self.env['ir.sequence'].next_by_code('product_seq')
    #
    #     return rec