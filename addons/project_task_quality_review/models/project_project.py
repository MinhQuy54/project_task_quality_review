from odoo import models, fields

class Project(models.Model):
    _inherit = 'project.project'

    quality_inspector_id = fields.Many2one(
        'res.users', 
        string='Quality Inspector',
        help="The user responsible for reviewing tasks in this project."
    )
