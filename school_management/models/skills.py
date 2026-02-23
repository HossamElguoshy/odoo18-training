from odoo import  models ,fields,api
from odoo.exceptions import ValidationError

class Skills(models.Model):
    _name="skills"
    _description = "skills"


    name=fields.Char()
    progress=fields.Float()


    _sql_constraints = [
    ('name_uniq', 'unique (name)', "Tag name already exists!"),
                   ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if  rec.name and len(rec.name)<3:
                raise ValidationError('the name must be greater than three litter')
















