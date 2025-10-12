{
    'name': 'Library Extensions',
    'version': '1.0',
    'summary': 'Extensions for the Library Management System',
    'author': 'Name of the Author',
    'category': 'Library',
    'depends': ['library'],
    'data':[
            'security/ir.model.access.csv',
            'views/library_book_view.xml',
            'views/library_book_category_view.xml',
            
        ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}