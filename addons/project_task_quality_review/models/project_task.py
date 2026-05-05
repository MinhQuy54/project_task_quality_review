from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class Task(models.Model):
    _inherit = 'project.task'

    is_done = fields.Boolean(
        string='Quality review passed',
        default=False,
        copy=False
    )
    quality_inspected_date = fields.Datetime(
        string='Quality Inspected Date',
        readonly=True,
        copy=False
    )

    def action_mark_review_passed(self):
        for task in self:
            task.write({
                'is_done': True,
                'quality_inspected_date': fields.Datetime.now()
            })

    def _assign_quality_inspector(self):
        for task in self:
            inspector = task.project_id.quality_inspector_id
            if inspector and inspector not in task.user_ids:
                task.user_ids = [(4, inspector.id)]

    def _is_stage_named(self, stage, name):
        return stage and stage.name == name

    @api.model_create_multi
    def create(self, vals_list):
        tasks = super().create(vals_list)
        for task in tasks:
            if task._is_stage_named(task.stage_id, 'Ready for Review'):
                task._assign_quality_inspector()
        return tasks

    def write(self, vals):
        if 'stage_id' in vals:
            new_stage = self.env['project.task.type'].browse(vals['stage_id'])

            if self._is_stage_named(new_stage, 'Done'):
                for task in self:
                    if not task.is_done and not vals.get('is_done'):
                        raise ValidationError(_(
                            "Task '%s' cannot be moved to Done because the Quality Review has not passed yet."
                        ) % task.name)

        result = super().write(vals)

        if 'stage_id' in vals:
            new_stage = self.env['project.task.type'].browse(vals['stage_id'])
            if self._is_stage_named(new_stage, 'Ready for Review'):
                self._assign_quality_inspector()

        return result
