from odoo import models, fields, api
from datetime import date


class InstitutionStudent(models.Model):
    _name = "institution.student"
    _description = "Student"

    student_number = fields.Char(readonly=True, copy=False, default="New")

    name = fields.Char(required=True)
    dob = fields.Date(string="Date of Birth")
    age = fields.Integer(compute="_compute_age", store=True)

    guardian_name = fields.Char()
    guardian_phone = fields.Char()

    course_id = fields.Many2one("institution.course", required=True)
    batch_id = fields.Many2one("institution.batch", required=True)

    fee_paid = fields.Boolean(compute="_compute_fee_paid", store=True)

    fee_ids = fields.One2many("institution.fee", "student_id", string="Fees")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("student_number", "New") == "New":
                vals["student_number"] = (
                    self.env["ir.sequence"].next_by_code("institution.student") or "New"
                )
        return super().create(vals_list)

    @api.depends("dob")
    def _compute_age(self):
        today = date.today()
        for rec in self:
            if rec.dob:
                rec.age = today.year - rec.dob.year - (
                    (today.month, today.day) < (rec.dob.month, rec.dob.day)
                )
            else:
                rec.age = 0

    @api.depends("fee_ids.state")
    def _compute_fee_paid(self):
        for rec in self:
            rec.fee_paid = any(f.state == "paid" for f in rec.fee_ids)
