# Project Task Quality Review

This Odoo 19 module implements a custom Task Quality Review workflow to ensure rigorous quality control within project management.

## 1. Business Context
In many professional environments, projects require a mandatory Quality Assurance (QA) step before tasks are officially completed. This module enables each project to have a designated **Quality Inspector** who is responsible for reviewing tasks when they reach the designated review stage.

## 2. Model Extensions
The module extends core Odoo models to support the quality workflow:
- **Project (`project.project`)**: Added `quality_inspector_id` (Many2one to `res.users`).
- **Task (`project.task`)**: 
    - `is_done`: Boolean field indicating if the quality review has passed.
    - `quality_inspected_date`: Datetime field recording the audit timestamp of the review.

## 3. Workflow Implementation
The task lifecycle follows a standard progression: **To-do → In Progress → Ready for Review → Done**.

- **Automated Assignment**: When a task is moved to the **'Ready for Review'** stage, the Project's Quality Inspector is automatically added to the task's assignees (`user_ids`).
- **Quality Approval**: The Inspector reviews the task and clicks the **"Mark Review Passed"** button. This action:
    - Sets `is_done` to `True`.
    - Automatically records the current timestamp in `quality_inspected_date`.
- **Integrity Validation**: The module enforces a server-side `ValidationError` that prevents any task from being moved to the **'Done'** stage unless the quality review has been passed (`is_done == True`).

## 4. Deployment & Installation

### Repository
- **Name**: `project_task_quality_review`
- **Odoo Version**: 19.0

### Installation Instructions

#### Using Docker (Recommended)
1. Clone the repository:
   ```bash
   git clone https://github.com/minhquy54/project_task_quality_review.git
   cd project_task_quality_review
   ```
2. Start the services:
   ```bash
   docker compose up -d
   ```
3. Access Odoo at `http://localhost:8069`.
4. Activate **Developer Mode** in Settings.
5. Go to **Apps** > **Update Apps List**.
6. Search for `Project Task Quality Review` and click **Install**.

#### Manual Installation
1. Copy the `addons/project_task_quality_review` folder into your Odoo addons path.
2. Restart your Odoo server.
3. Update the Apps list and install the module from the Apps menu.

---
*Developed as part of the Basic Module Development challenge.*
