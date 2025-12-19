from odoo import models, fields, api
from datetime import date

class InstitutionBatch(models.Model):
    _name = "institution.batch"
    _description = "Batch"

    name = fields.Char(required=True)
    course_id = fields.Many2one("institution.course", required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)

    status = fields.Selection(
        [("running", "Running"), ("completed", "Completed")],
        compute="_compute_status",
        store=True,
        default="running",
    )

    student_ids = fields.One2many("institution.student", "batch_id", string="Students")

    @api.depends("end_date")
    def _compute_status(self):
        today = date.today()
        for rec in self:
            if rec.end_date and rec.end_date < today:
                rec.status = "completed"
            else:
                rec.status = "running"
#Batch status auto-updates to “Completed” after end date