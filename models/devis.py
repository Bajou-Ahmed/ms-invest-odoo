from odoo import models, fields, api

class Devis(models.Model):
    _name = 'ms.devis'
    _description = 'Demande de Devis'
    _order = 'date_demande desc'

    name         = fields.Char(string='Référence', readonly=True, default='Nouveau')
    client_id    = fields.Many2one('ms.client', string='Client', required=True)
    chariot_id   = fields.Many2one('ms.chariot', string='Chariot')
    date_demande = fields.Date(string='Date demande', default=fields.Date.today)
    type_demande = fields.Selection([
        ('achat',    'Achat'),
        ('location', 'Location'),
        ('sav',      'SAV'),
    ], string='Type', required=True, default='achat')
    message      = fields.Text(string='Message')
    statut       = fields.Selection([
        ('nouveau',   'Nouveau'),
        ('en_cours',  'En cours'),
        ('envoye',    'Envoyé'),
        ('accepte',   'Accepté'),
        ('refuse',    'Refusé'),
    ], string='Statut', default='nouveau')
    montant      = fields.Float(string='Montant (DH)')
    notes        = fields.Text(string='Notes internes')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('ms.devis') or 'Nouveau'
        return super().create(vals_list)

    def action_en_cours(self):
        self.statut = 'en_cours'

    def action_envoyer(self):
        self.statut = 'envoye'

    def action_accepter(self):
        self.statut = 'accepte'
        if self.client_id.email:
            mail_values = {
                'subject': 'Votre devis MS Invest a ete accepte',
                'email_to': self.client_id.email,
                'body_html': f'''
                    <div style="font-family: Arial; padding: 20px; max-width: 600px;">
                        <div style="background-color: #1d3557; padding: 20px; text-align: center;">
                            <h2 style="color: white; margin: 0;">
                                <span style="color: #e63946;">MS</span> Invest
                            </h2>
                        </div>
                        <div style="padding: 30px; background-color: #f8f9fa;">
                            <p>Bonjour <strong>{self.client_id.name}</strong>,</p>
                            <p>Nous avons le plaisir de vous informer que votre demande
                            <strong>{self.name}</strong> a ete
                            <strong style="color: green;">acceptee</strong>.</p>
                            <div style="background-color: #d4edda; border-left: 4px solid green;
                                        padding: 15px; margin: 20px 0;">
                                Notre equipe vous contactera tres prochainement au
                                <strong>{self.client_id.telephone or 'numero enregistre'}</strong>
                                pour finaliser les details.
                            </div>
                            <p>Merci de votre confiance.</p>
                            <br/>
                            <p>Cordialement,</p>
                            <p><strong>L equipe MS Invest</strong><br/>
                            Tel : 0522 011 011 | GSM : 0663 233 573<br/>
                            Email : Msinvest@stillmaroc.com<br/>
                            55, Lot Soufiane, Sidi Maarouf, Casablanca</p>
                        </div>
                        <div style="background-color: #1d3557; padding: 10px;
                                    text-align: center; color: #adb5bd; font-size: 12px;">
                            MS Invest - Distributeur officiel STILL au Maroc
                        </div>
                    </div>
                ''',
            }
            self.env['mail.mail'].sudo().create(mail_values).send()

    def action_refuser(self):
        self.statut = 'refuse'
        if self.client_id.email:
            mail_values = {
                'subject': 'Votre demande MS Invest',
                'email_to': self.client_id.email,
                'body_html': f'''
                    <div style="font-family: Arial; padding: 20px; max-width: 600px;">
                        <div style="background-color: #1d3557; padding: 20px; text-align: center;">
                            <h2 style="color: white; margin: 0;">
                                <span style="color: #e63946;">MS</span> Invest
                            </h2>
                        </div>
                        <div style="padding: 30px; background-color: #f8f9fa;">
                            <p>Bonjour <strong>{self.client_id.name}</strong>,</p>
                            <p>Nous vous informons que votre demande
                            <strong>{self.name}</strong> n a pas pu etre traitee
                            pour le moment.</p>
                            <div style="background-color: #f8d7da; border-left: 4px solid #dc3545;
                                        padding: 15px; margin: 20px 0;">
                                N hesitez pas a nous recontacter pour toute autre demande.
                                Nous serons ravis de vous aider.
                            </div>
                            <p>Nous restons a votre disposition.</p>
                            <br/>
                            <p>Cordialement,</p>
                            <p><strong>L equipe MS Invest</strong><br/>
                            Tel : 0522 011 011 | GSM : 0663 233 573<br/>
                            Email : Msinvest@stillmaroc.com<br/>
                            55, Lot Soufiane, Sidi Maarouf, Casablanca</p>
                        </div>
                        <div style="background-color: #1d3557; padding: 10px;
                                    text-align: center; color: #adb5bd; font-size: 12px;">
                            MS Invest - Distributeur officiel STILL au Maroc
                        </div>
                    </div>
                ''',
            }
            self.env['mail.mail'].sudo().create(mail_values).send()