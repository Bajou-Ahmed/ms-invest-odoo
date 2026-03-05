from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Location(models.Model):
    _name = 'ms.location'
    _description = 'Contrat de Location'
    _order = 'date_debut desc'

    name        = fields.Char(string='Référence', readonly=True, default='Nouveau')
    client_id   = fields.Many2one('ms.client', string='Client', required=True)
    chariot_id  = fields.Many2one('ms.chariot', string='Chariot', required=True)
    date_debut  = fields.Date(string='Date début', required=True)
    date_fin    = fields.Date(string='Date fin', required=True)
    prix_jour   = fields.Float(string='Prix / jour (DH)')
    statut      = fields.Selection([
        ('en_cours',  'En cours'),
        ('termine',   'Terminé'),
        ('annule',    'Annulé'),
    ], string='Statut', default='en_cours')
    notes       = fields.Text(string='Notes')

    duree = fields.Integer(
        string='Durée (jours)',
        compute='_compute_duree',
        store=True
    )
    montant_total = fields.Float(
        string='Montant total (DH)',
        compute='_compute_montant',
        store=True
    )

    @api.depends('date_debut', 'date_fin')
    def _compute_duree(self):
        for r in self:
            if r.date_debut and r.date_fin:
                r.duree = (r.date_fin - r.date_debut).days
            else:
                r.duree = 0

    @api.depends('duree', 'prix_jour')
    def _compute_montant(self):
        for r in self:
            r.montant_total = r.duree * r.prix_jour

    @api.constrains('date_debut', 'date_fin')
    def _check_dates(self):
        for r in self:
            if r.date_fin and r.date_debut and r.date_fin < r.date_debut:
                raise ValidationError("La date de fin doit être après la date de début !")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('ms.location') or 'Nouveau'
        return super().create(vals_list)