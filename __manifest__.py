{
    'name': 'Mi Modulo',
    'version': '1.0',
    'summary': 'Este es un módulo de prueba para aprender Odoo.',
    'description': 'Módulo creado como parte del ejercicio.',
    'author': 'nora',
    'website': 'https://www.example.com',
    'category': 'Human Resources/Employees',
    'depends': ['base' , 'hr'],
    'data': ['security/security.xml',
        'security/ir.model.access.csv',
        "views/hr_employee_views.xml"
        ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}



