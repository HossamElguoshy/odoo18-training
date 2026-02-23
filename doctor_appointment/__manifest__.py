{
'name': 'Hospital - Doctor Appointments',
'version': '1.0.0',
'summary': 'Manage doctors, schedules and patient appointments',
'author': 'Generated for Hossam',
'category': 'Healthcare',
'depends': ['base', 'account', 'calendar'],
'data': [

'security/ir.model.access.csv',
'views/menus.xml',
'views/doctor_views.xml',
'views/schedule_views.xml',
'views/specialty_views.xml',
'views/appointment_views.xml',


],
'installable': True,
'application': True,
}