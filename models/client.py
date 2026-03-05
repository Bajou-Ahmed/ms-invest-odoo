from odoo import models, fields

class Client(models.Model):
    _name = 'ms.client'
    _description = 'Client MS Invest'
    _order = 'name asc'

    name        = fields.Char(string='Nom / Société', required=True)
    telephone   = fields.Char(string='Téléphone')
    email       = fields.Char(string='Email')
    ville       = fields.Char(string='Ville')
    adresse     = fields.Text(string='Adresse')
    type_client = fields.Selection([
        ('particulier', 'Particulier'),
        ('entreprise',  'Entreprise'),
    ], string='Type', default='entreprise')
    actif       = fields.Boolean(default=True)

    # Relations
    devis_ids    = fields.One2many('ms.devis', 'client_id', string='Devis')
    location_ids = fields.One2many('ms.location', 'client_id', string='Locations')
    sav_ids      = fields.One2many('ms.sav', 'client_id', string='Interventions SAV')

    nb_devis = fields.Integer(
        string='Devis',
        compute='_compute_stats'
    )
    nb_locations = fields.Integer(
        string='Locations',
        compute='_compute_stats'
    )

    def _compute_stats(self):
        for c in self:
            c.nb_devis    = len(c.devis_ids)
            c.nb_locations = len(c.location_ids)