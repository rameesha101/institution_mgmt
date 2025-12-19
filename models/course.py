from odoo import models, fields

class InstitutionCourse(models.Model):
    _name = "institution.course"
    _description = "Course"

    name = fields.Char(string="Title", required=True)
    code = fields.Char(required=True)
    description = fields.Text()
    duration = fields.Char()
    teacher_id = fields.Many2one("institution.teacher", string="Teacher")
    category_ids = fields.Many2many("institution.category", string="Categories")

    student_ids = fields.One2many("institution.student", "course_id", string="Students")
