from odoo import fields, models, api


class EmployeeDocument(models.Model):


   _name = 'employee.decument'

   _description = 'Employee Documents'

   name = fields.Char(string="Document Name", required=True)
   document_type = fields.Selection([
       ('id', 'National ID'),
       ('passport', 'Passport'),
       ('contract', 'Contract'),
       ('certificate', 'Certificate'),
   ], string="Type")

   file = fields.Binary(string="File")
   employee_id = fields.Many2one('hr.employee', string="Employee", ondelete='cascade')





