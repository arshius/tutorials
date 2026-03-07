{
    'name': "Test Module",
    'version': "0.1",
    'depends': ['base'],
    'author': "NCA",
    'category': 'Tests/Module',
    'description': """
        For testing purpose
    """,
    'data': [
        'security/res_groups.xml',
        'security/ir.model.access.csv',
        'views/test_module_property_views.xml',
        'views/test_module_menus.xml',
    ],
    'demo': [
        'demo/demo_data.xml',
    ],
}
