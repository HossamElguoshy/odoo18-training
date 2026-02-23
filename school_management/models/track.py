from odoo import  models ,fields

class Track(models.Model):
    _name="track"
    _description = "track"
    _rec_name = 'title'

    title=fields.Char()
    description=fields.Html()
    students_ids=fields.One2many('student','track_id')

    _sql_constraints = [
        ('name_uniq', 'unique (title)', "Tag name already exists!"),
    ]













