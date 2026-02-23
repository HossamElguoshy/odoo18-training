from odoo import models ,fields

class WizardCreateTrack(models.TransientModel):

    _name = "wizard.create.track"
    _description = 'Wizard Create Track'


    title=fields.Char()
    description=fields.Html()
    def action_create_track_wizard(self):
        self.env['track'].create({
            'title':self.title,
            'description':self.description

        })
