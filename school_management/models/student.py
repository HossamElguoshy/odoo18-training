from email.policy import default

import requests

from odoo import  models ,fields,api
from odoo.exceptions import UserError
from odoo.http import request


class Student(models.Model):
    _name="student"
    _description = "student"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    # _log_access=False
    name= fields.Char(string="Name")
    age=fields.Integer(string="Age" , tracking=True)
    email=fields.Char(string="Email")
    is_graduated=fields.Boolean(string="IS_Graduated")
    hobbies=fields.Selection([('1',"Gaming") , ('2','Swimming')],string="Hobbies")
    birth_date=fields.Date(string="Birth_Date")
    track_id=fields.Many2one('track')
    skills_ids=fields.Many2many('skills')
    state=fields.Selection([('draft','Draft'),('in_progress','In_progress'),('done','Done')], default='draft')

    def action_draft(self):
        for rec in self:
            rec.state='draft'

    def action_in_progress(self):
        for rec in self:
            rec.state = 'in_progress'

    def action_done(self):
        for rec in self:
            rec.state = 'done'

    @api.model_create_multi
    def create(self, vals):
        rec = super().create(vals)
        print('crate',vals)
        if rec.email and '@' not in rec.email:
            rec.email+='@gmail.com'
        return rec

    def write(self, vals):
        rec=super().write(vals)
        print('update',vals)
        if  'age' in vals and vals['age'] < 18:
          print('less than 18')
        return rec
    def unlink(self):
      print(self.id)
      if self.track_id:
          raise UserError('con not delete student to register in track')
      return super().unlink()

    def copy(self,default=None):
        print('dublicate')
        return super().copy(default)

    def action_open_wizard(self):
        # action=self.env["ir.actions.actions"]._for_xml_id('school_management.wizard_create_track_act_window')
        # action=self.env.ref('school_management.wizard_create_track_act_window').read()[0]
        # print(action)
        # return action
        res=requests.get('https://dummyjson.com/products')
        print(res.json())
        products=res.json()['products']
        print(products)
        product_vals=[]
        for product in products:
            product_vals.append({
                'name':product.get('title'),
                 'list_price':product.get('price')
            })
        self.env['product.template'].create(product_vals)




    def open_track_with_button_box(self):
        action=self.env.ref('school_management.track_act_window').read()[0]
        view_id=self.env.ref("school_management.track_form_view").id
        action['res_id']=self.track_id.id
        action['views']=[[view_id,'form']]
        return action