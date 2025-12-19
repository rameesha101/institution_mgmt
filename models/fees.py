from odoo import models, fields

class InstitutionFee(models.Model):
    _name = "institution.fee"
    _description = "Student Fee"

    student_id = fields.Many2one("institution.student", required=True, ondelete="cascade")
    date = fields.Date(default=fields.Date.today)
    amount = fields.Float()
    state = fields.Selection([("pending", "Pending"), ("paid", "Paid")], default="pending", required=True)

#Simple fee model linked to students with status tracking