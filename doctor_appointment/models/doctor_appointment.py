from datetime import date, datetime

from odoo import  models ,fields,api
from odoo.exceptions import ValidationError


class DoctorAppointment(models.Model):
    _name = 'doctor.appointment'
    _description = "Doctor Appointment"

    name = fields.Char(string='Reference', required=True, copy=False, readonly=True, default='New')
    patient_id = fields.Many2one('res.partner', string='Patient', required=True)
    doctor_id = fields.Many2one('doctor.doctor', string='Doctor', required=True)
    appointment_datetime = fields.Datetime(string='Appointment DateTime', required=True)
    duration = fields.Integer(string='Duration (minutes)', default=30)
    state = fields.Selection([('draft', 'Draft'), ('confirmed', 'Confirmed'), ('done', 'Done'), ('cancelled', 'Cancelled')], default='draft')
    price = fields.Float(string='Price')
    invoice_id = fields.Many2one('account.move', string='Invoice')
    time_slot=fields.Float(string='Time slot', required=True)


    def action_draft(self):
        for rec in self :
            rec.state='draft'

    def action_confirmed(self):
        for rec in self :
            rec.state='confirmed'

    def action_done(self):
        for rec in self :
            rec.state='done'

    def action_cancelled(self):
        for rec in self :
            rec.state='cancelled'

    @api.constrains('doctor_id','appointment_datetime','patient_id')
    def validation_method(self):

        for rec in self :

            if not rec.doctor_id:
                raise ValidationError('please enter the doctor ')


            ps_weekday=self.appointment_datetime.weekday()

            print (ps_weekday)

            schedule=rec.doctor_id.schedule_ids.filtered(lambda s: s.day_of_week==str(ps_weekday))
            print(schedule)
            if not schedule:
                raise ValidationError("this day not in schedule doctor")


            now=datetime.now()
            if rec.appointment_datetime < now:
                raise ValidationError(" can not book date in the past")


            overload=self.search([
                ('doctor_id','=',rec.doctor_id.id),
                ('appointment_datetime','=',rec.appointment_datetime),
                ('time_slot','=',rec.time_slot),
                ('id','!=',rec.id),
                ('state', 'in', ('draft', 'confirmed'))
            ])

            if overload:
                raise ValidationError("overloading")



            ok =False
            for s in schedule:
                if rec.time_slot  <= s.end_time and rec.time_slot >= s.start_time :
                    ok = True
                    break

            if not ok:
                raise ValidationError(' time slot in the out doctor time')
