from odoo import models, fields

class Attendance(models.Model):
    _name = 'school.attendance'
    _description = 'Attendance'

    student_id = fields.Many2one('school.student', string='Student', required=True)
    class_id = fields.Many2one('school.class', string='Class', required=True)
    date = fields.Date(default=fields.Date.context_today)
    status = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
    ], default='present')
