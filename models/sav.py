from odoo import models, fields, api

class SAV(models.Model):
    _name = 'ms.sav'
    _description = 'Intervention SAV'
    _order = 'date_intervention desc'

    name               = fields.Char(string='Référence', readonly=True, default='Nouveau')
    client_id          = fields.Many2one('ms.client', string='Client', required=True)
    chariot_id         = fields.Many2one('ms.chariot', string='Chariot')
    date_intervention  = fields.Date(string='Date', default=fields.Date.today)
    type_intervention  = fields.Selection([
        ('entretien',    'Entretien mensuel'),
        ('reparation',   'Réparation'),
        ('intervention', 'Intervention rapide'),
        ('pieces',       'Pièces de rechange'),
    ], string='Type', required=True)
    description        = fields.Text(string='Description du problème')
    travaux            = fields.Text(string='Travaux effectués')
    technicien         = fields.Char(string='Technicien')
    statut             = fields.Selection([
        ('ouvert',      'Ouvert'),
        ('en_cours',    'En cours'),
        ('termine',     'Terminé'),
    ], string='Statut', default='ouvert')
    cout               = fields.Float(string='Coût (DH)')
    notes              = fields.Text(string='Notes')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('ms.sav') or 'Nouveau'
        return super().create(vals_list)

    def action_terminer(self):
        self.statut = 'termine'