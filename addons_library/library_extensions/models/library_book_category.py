from odoo import models, fields, api
from odoo.exceptions import ValidationError

class BookCategory(models.Model):
    _name = 'library.book.category'
    _description = 'Book Category'
    _rec_name = 'name'

    name = fields.Char(
        string='Category Name',
        required=True,
    )

    _sql_constraints = [
        ('unique_category_name', 'unique(name)', 'This category is already existing.')
    ]

    @api.constrains('name')
    def _check_unique_category_name(self):
        for record in self:
            existing = self.search([
                ('name', '=', record.name),
                ('id', '!=', record.id)
            ])
            if existing:
                raise ValidationError("This category is already existing.")
