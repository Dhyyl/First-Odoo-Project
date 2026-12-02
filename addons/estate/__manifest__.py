{
    'name': 'Real Estate',
    'version': '18.0.1.0.0',
    'summary': 'Real estate property management, offers, PDF reports, and OWL dashboard',
    'category': 'Sales',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_type_views.xml',
        'views/estate_property_views.xml',
        'views/res_users_views.xml',
        'views/estate_menus.xml',
        'report/estate_property_reports.xml',
        'report/estate_property_templates.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'estate/static/src/dashboard/estate_dashboard.js',
            'estate/static/src/dashboard/estate_dashboard.xml',
            'estate/static/src/dashboard/estate_dashboard.scss',
        ],
    },
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
