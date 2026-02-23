from datetime import date

from odoo import fields, models, api
from odoo.exceptions import ValidationError


class Employee(models.Model):

    _inherit = 'hr.employee'

    national_id=fields.Char(string="Natinal Id")
    document_ids=fields.One2many('employee.decument','employee_id')

    joining_date=fields.Date(string="Join Date")
    experience_years=fields.Float(string="Experience(years)", compute="_compute_experience_years")
    state=fields.Selection([
        ('new','New'),
        ('under_training','Under_Training'),
        ('active','Active'),
        ('resigned','Resigned')
    ])


    attendances_total=fields.Integer(string="attendance(records)",compute='_compute_total_record_attendance')

    @api.depends("attendance_ids")
    def _compute_total_record_attendance(self):

        self.attendances_total=self.env["hr.attendance"].search_count([('employee_id','=',self.id)])












    @api.depends("joining_date")
    def _compute_experience_years(self):
        today=date.today()
        for rec in self:
            if rec.joining_date:
                delta= today - rec.joining_date
                rec.experience_years=round(delta.days/365,2)
            else:
                rec.experience_years=0.0


    def action_new(self):
        for rec in self:
            rec.state="new"

    def action_under_training(self):
        for rec in self:
            rec.state="under_training"

    def action_active(self):
        for rec in self:
            rec.state="active"

    def action_resigned(self):
        for rec in self:
            rec.state="resigned"


    @api.constrains("joining_date")
    def check_joining_date_national_id(self):
        for rec in self:
          if rec.joining_date and rec.joining_date > date.today():
              raise ValidationError("لا يمكن ان يكون تاريج التعين في المستقبل")

          if rec.state == "active" and not rec.national_id:
              raise ValidationError("لا يمكن تفعيل الموظف بدون رقم قومي")



    def action_attendance(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Attendances",
            "res_model": "hr.attendance",
            "view_mode": "list,form",
            "domain": [("employee_id", "=", self.id)],
            "context": {"default_employee_id": self.id},
        }