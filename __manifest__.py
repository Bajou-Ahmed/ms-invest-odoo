{
    'name': 'MS Invest - Gestion Chariots Elevateurs',
    'version': '1.0',
    'summary': 'Gestion du parc, clients, devis, location et SAV',
    'author': 'MS Invest',
    'category': 'Sales',
    'depends': ['base', 'website', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/chariot_views.xml',
        'views/client_views.xml',
        'views/devis_views.xml',
        'views/location_views.xml',
        'views/sav_views.xml',
        'views/menu.xml',
        'templates/website.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'ms_invest/static/src/css/style.css',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': True,
}