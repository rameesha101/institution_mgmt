from odoo import models, fields, api

class InstitutionAttendance(models.Model):
    _name = "institution.attendance"
    _description = "Attendance"

    date = fields.Date(default=fields.Date.today, required=True)
    batch_id = fields.Many2one("institution.batch", required=True)
    line_ids = fields.One2many("institution.attendance.line", "attendance_id", string="Lines")

    @api.onchange("batch_id")
    def _onchange_batch_id(self):
        if not self.batch_id:
            self.line_ids = [(5, 0, 0)]
            return

        lines = []
        for student in self.batch_id.student_ids:
            lines.append((0, 0, {"student_id": student.id, "present": True}))
        self.line_ids = [(5, 0, 0)] + lines

class InstitutionAttendanceLine(models.Model):
    _name = "institution.attendance.line"
    _description = "Attendance Line"

    attendance_id = fields.Many2one("institution.attendance", required=True, ondelete="cascade")
    student_id = fields.Many2one("institution.student", required=True)
    present = fields.Boolean(default=True)
