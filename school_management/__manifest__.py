{
    'name': 'School Management',
    'version': '1.0',
    'summary': 'Management of school records and operations',
    'sequence': 1,
    'description': """ 
        This module is used to manage school data 
        such as students, teachers, and classes.
    """,
    'category': 'Education',
    'author': 'Hossam Elguoshy',
    'license': 'LGPL-3',
    'depends': ['base' ,'mail','sale' ,'accountant','hr', 'hr_contract'],
    'data': [  'views/student.xml',
              'views/track.xml',
               'wizard/wizard_create_track.xml',
              'views/skills.xml',
              'views/sale_order_view.xml',
              'views/account_move_view.xml',
              'views/employee_inhert.xml',
              'views/contract_inhert.xml',

              'reports/student_report.xml',
              'reports/hr_employee.xml',

              'views/menus.xml',

    ],
    'assets': {'web.report_assets_common':['/school_management/static/src/css/font.css']},
    'installable': True,
    'application': True,
    'auto_install': False,

}

