from odoo import models, fields

class InstitutionCategory(models.Model):
    _name = "institution.category"
    _description = "Course Category"

    name = fields.Char(required=True)
    course_ids = fields.Many2many("institution.course", string="Courses")
