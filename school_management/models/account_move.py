from odoo import fields, models, api


class AccountMove(models.Model):

    _inherit = 'account.move'

    def action_do_some_thing(self):
        print("in side accounting")






