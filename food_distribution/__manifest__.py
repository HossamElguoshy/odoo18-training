{
'name': 'Food Distribution Management',
'version': '1.0',
'summary': 'Food products, stock, sales and invoices',
'category': 'Sales',
'author': 'Training Project',
'depends': [
  'base',

  'purchase',
  'sale',
           ],
'data': [
 'security/ir.model.access.csv',
    'views/menus.xml',
    'views/product_view.xml',
    'views/customer_view.xml',
    'views/sale_order_view.xml',


             ],
'installable': True,
'application': True,
}
