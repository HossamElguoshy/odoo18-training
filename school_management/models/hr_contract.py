from datetime import date

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class Contract(models.Model):

    _inherit = 'hr.contract'

    housing_allowance=fields.Float(string="Housing allowance")













