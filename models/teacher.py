from odoo import models, fields

class InstitutionTeacher(models.Model):
    _name = "institution.teacher"
    _description = "Teacher"

    name = fields.Char(required=True)
    phone = fields.Char()
    email = fields.Char()
    expertise = fields.Char()
    course_ids = fields.One2many("institution.course", "teacher_id", string="Courses")
