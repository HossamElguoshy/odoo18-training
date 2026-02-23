from odoo import  models ,fields,api

class Doctor(models.Model):
    _name = 'doctor.doctor'
    _description = "Doctor"


    name= fields.Char(string="Name")
    partner_id=fields.Many2one('res.partner')
    specialty_id=fields.Many2one('doctor.specialty',string='Speciality')
    schedule_ids=fields.One2many('doctor.schedule', 'doctor_id' )
    appointment_ids=fields.One2many('doctor.appointment','doctor_id')
    user_id=fields.Many2one('res.users' , string='User')







