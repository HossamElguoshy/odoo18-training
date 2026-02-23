from odoo import  models ,fields,api

class DoctorSpecialty(models.Model):
    _name = 'doctor.specialty'
    _description = "Doctor Specialty"

    name = fields.Char(string='Name', required=True)
    description = fields.Text(string='Description')








