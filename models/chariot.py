from odoo import models, fields, api

class Chariot(models.Model):
    _name = 'ms.chariot'
    _description = 'Chariot Elevateur'
    _order = 'name asc'

    name            = fields.Char(string='Nom', required=True)
    reference       = fields.Char(string='Numéro équipement')
    marque          = fields.Selection([
        ('linde', 'Linde'),
        ('still', 'Still'),
    ], string='Marque', required=True)
    type_chariot    = fields.Selection([
        ('frontal',     'Frontal électrique'),
        ('retractable', 'Rétractable'),
        ('tracteur',    'Tracteur'),
        ('transpalette','Transpalette'),
        ('gerbeur',     'Gerbeur'),
        ('nacelle',     'Nacelle'),
    ], string='Type', required=True)
    etat            = fields.Selection([
        ('neuf',      'Neuf'),
        ('occasion',  'Occasion'),
        ('location',  'En location'),
    ], string='État', required=True, default='occasion')
    disponibilite   = fields.Selection([
        ('disponible', 'Disponible'),
        ('vendu',      'Vendu'),
        ('loue',       'Loué'),
        ('sav',        'En SAV'),
    ], string='Disponibilité', default='disponible')
    modele          = fields.Char(string='Modèle/Type')
    mat             = fields.Selection([
        ('std',     'Standard'),
        ('duplex',  'Duplex'),
        ('triplex', 'Triplex'),
    ], string='Mât')
    capacite        = fields.Float(string='Capacité de charge (kg)')
    hauteur_levee   = fields.Float(string='Hauteur de levée (mm)')
    hauteur_mat     = fields.Float(string='Hauteur mât baissé (mm)')
    annee           = fields.Integer(string='Année')
    prix            = fields.Float(string='Prix (DH)')
    description     = fields.Text(string='Description')
    image           = fields.Binary(string='Photo')
    actif           = fields.Boolean(default=True)

    # Relations
    devis_ids       = fields.One2many('ms.devis', 'chariot_id', string='Devis')
    location_ids    = fields.One2many('ms.location', 'chariot_id', string='Locations')
    sav_ids         = fields.One2many('ms.sav', 'chariot_id', string='Interventions SAV')

    nb_devis        = fields.Integer(
        string='Nombre de devis',
        compute='_compute_nb_devis'
    )

    @api.depends('devis_ids')
    def _compute_nb_devis(self):
        for c in self:
            c.nb_devis = len(c.devis_ids)