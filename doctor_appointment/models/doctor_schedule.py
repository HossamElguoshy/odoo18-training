from odoo import  models ,fields,api

class DoctorSchedule(models.Model):
    _name = 'doctor.schedule'
    _description = "Doctor Schedule"


    doctor_id= fields.Many2one('doctor.doctor',string='Doctor')
    day_of_week=fields.Selection([
        ('0', 'Monday'),
        ('1', 'Tuesday'),
        ('2', 'Wednesday'),
        ('3', 'Thursday'),
        ('4', 'Friday'),
        ('5', 'Saturday'),
        ('6', 'Sunday'),
    ], string='Day of Week', required=True)

    start_time=fields.Float(string='start date (hours)', required=True)
    end_time=fields.Float(string='End date (hours)', required=True)







