from odoo import http
from odoo.http import request

class MSInvestWebsite(http.Controller):

    # ── Page d'accueil ─────────────────────────────
    @http.route('/', type='http', auth='public', website=True)
    def accueil(self, **kwargs):
        chariots_neufs = request.env['ms.chariot'].sudo().search([
            ('etat', '=', 'neuf'),
            ('disponibilite', '=', 'disponible'),
        ], limit=6)
        chariots_occasion = request.env['ms.chariot'].sudo().search([
            ('etat', '=', 'occasion'),
            ('disponibilite', '=', 'disponible'),
        ], limit=6)
        return request.render('ms_invest.template_accueil', {
            'chariots_neufs': chariots_neufs,
            'chariots_occasion': chariots_occasion,
        })

    # ── Catalogue chariots ─────────────────────────
    @http.route('/catalogue', type='http', auth='public', website=True)
    def catalogue(self, etat=None, marque=None, type_chariot=None, **kwargs):
        domain = [('actif', '=', True)]
        if etat:
            domain.append(('etat', '=', etat))
        if marque:
            domain.append(('marque', '=', marque))
        if type_chariot:
            domain.append(('type_chariot', '=', type_chariot))
        chariots = request.env['ms.chariot'].sudo().search(domain)
        return request.render('ms_invest.template_catalogue', {
            'chariots': chariots,
            'etat': etat,
            'marque': marque,
        })

    # ── Détail chariot ─────────────────────────────
    @http.route('/catalogue/<int:chariot_id>', type='http', auth='public', website=True)
    def detail_chariot(self, chariot_id, **kwargs):
        chariot = request.env['ms.chariot'].sudo().browse(chariot_id)
        if not chariot.exists():
            return request.not_found()
        return request.render('ms_invest.template_detail_chariot', {
            'chariot': chariot,
        })

    # ── Page location ──────────────────────────────
    @http.route('/location', type='http', auth='public', website=True)
    def location(self, **kwargs):
        chariots = request.env['ms.chariot'].sudo().search([
            ('disponibilite', '=', 'disponible'),
        ])
        return request.render('ms_invest.template_location', {
            'chariots': chariots,
        })

    # ── Page SAV ───────────────────────────────────
    @http.route('/sav', type='http', auth='public', website=True)
    def sav(self, **kwargs):
        return request.render('ms_invest.template_sav', {})

    # ── Formulaire de contact ──────────────────────
    @http.route('/contact', type='http', auth='public', website=True, methods=['GET', 'POST'])
    def contact(self, **kwargs):
        if request.httprequest.method == 'POST':
            nom     = kwargs.get('nom', '')
            email   = kwargs.get('email', '')
            tel     = kwargs.get('telephone', '')
            sujet   = kwargs.get('sujet', 'achat')
            message = kwargs.get('message', '')

            # Chercher ou créer le client
            client = request.env['ms.client'].sudo().search([
                ('email', '=', email)
            ], limit=1)
            if not client:
                client = request.env['ms.client'].sudo().create({
                    'name': nom,
                    'email': email,
                    'telephone': tel,
                })

            # Créer le devis
            request.env['ms.devis'].sudo().create({
                'client_id': client.id,
                'type_demande': sujet,
                'message': message,
            })

            return request.render('ms_invest.template_merci', {
                'nom': nom,
            })

        return request.render('ms_invest.template_contact', {})