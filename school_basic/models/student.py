from odoo import models, fields, api

class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'

    name = fields.Char(required=True)
    age = fields.Integer()
    guardian_name = fields.Char(string='Guardian Name')
    phone = fields.Char()
    student_code = fields.Char(string='Student ID', copy=False, readonly=True)
    enrollment_ids = fields.One2many('school.enrollment', 'student_id', string='Enrollments')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('student_code'):
                seq = self.env['ir.sequence'].next_by_code('school.student') or 'NEW'
                vals['student_code'] = seq
        return super().create(vals_list)
