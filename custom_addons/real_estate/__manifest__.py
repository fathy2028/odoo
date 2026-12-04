{
    'name': 'Real Estate',
    'version': '20.0.1.0.0',
    'category': 'Real Estate/Brokerage',
    'summary': 'Manage real estate properties',
    'description': 'Track real estate properties, their characteristics, and lifecycle from listing to sale.',
    'author': 'Fathy Nassef',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'data/estate_property_type_data.xml',
        'data/estate_property_tag_data.xml',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_property_views.xml',
        'views/estate_menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'real_estate/static/src/css/property.css',
        ],
    },
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
