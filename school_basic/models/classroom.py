from odoo import models, fields

class SchoolClass(models.Model):
    _name = 'school.class'
    _description = 'Class'

    name = fields.Char(required=True)
    year = fields.Char(string='Academic Year')
    teacher_id = fields.Many2one('school.teacher', string='Class Teacher')
    enrollment_ids = fields.One2many('school.enrollment', 'class_id', string='Enrollments')
