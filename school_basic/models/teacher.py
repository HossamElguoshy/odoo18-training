from odoo import models, fields

class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher'

    name = fields.Char(required=True)
    subject = fields.Char()
    phone = fields.Char()
    class_ids = fields.One2many('school.class', 'teacher_id', string='Classes')
