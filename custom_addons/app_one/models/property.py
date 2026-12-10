from odoo import fields, models


class Property(models.Model):
    _name = 'property'
    _description = 'Property'

    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date()
    selling_price = fields.Float()
    bedrooms = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garage_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West'),
    ])
    state = fields.Selection([
        ('under_construction', 'Under Construction'),
        ('constructed', 'Constructed'),
        ('reserved', 'Reserved'),
    ], default='under_construction')
