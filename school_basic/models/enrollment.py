from odoo import models, fields

class Enrollment(models.Model):
    _name = 'school.enrollment'
    _description = 'Student Enrollment'

    student_id = fields.Many2one('school.student', string='Student', required=True)
    class_id = fields.Many2one('school.class', string='Class', required=True)
    date_enrolled = fields.Date(default=fields.Date.context_today)
    state = fields.Selection([
        ('draft', 'Pending'),
        ('confirmed', 'Confirmed'),
    ], default='draft')
