{
    'name': 'App One',
    'author': 'Your Name',
    'category': '',
    'version': '20.0.1.0.0',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.access.csv',
        'views/base_menu.xml',
        'views/property_view.xml',
        'views/dashboard_action.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'app_one/static/src/css/property.css',
            'app_one/static/src/components/dashboard/dashboard.js',
            'app_one/static/src/components/dashboard/dashboard.xml',
        ],
    },
    'application': True,
    'license': 'LGPL-3',
}
