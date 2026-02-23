from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Sale_Order(models.Model):
    _inherit = 'sale.order'

    @api.constrains('order_line')
    def _check_stock_availability(self):
        for order in self:
            for line in order.order_line:
                product = line.product_id
                if product.type == 'product':
                    if line.product_uom_qty > product.qty_available:
                        raise ValidationError(
                            f'Not enough stock for product {product.name}'
                        )