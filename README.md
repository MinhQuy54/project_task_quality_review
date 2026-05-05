# Project Task Quality Review Module

This Odoo 19 module implements a quality review workflow for project tasks.

## Features
- **Project Quality Inspector**: Assign a specific user as a Quality Inspector for each project.
- **Auto-assignment**: Tasks moving to the 'Ready for Review' stage are automatically assigned to the Project's Quality Inspector.
- **Review Verification**: Tasks cannot be moved to the 'Done' stage unless the Quality Inspector has marked the review as passed.
- **Audit Trail**: Records the date and time when the quality review was passed.

## Installation Instructions

### Using Docker (Recommended)
1. Ensure you have Docker and Docker Compose installed.
2. Clone this repository into your Odoo addons directory or use the provided `docker-compose.yml`.
3. Place the `project_task_quality_review` folder inside the `addons` directory.
4. Run:
   ```bash
   docker compose up -d
   ```
5. Log in to Odoo, activate **Developer Mode**.
6. Go to **Apps** -> **Update Apps List**.
7. Search for `Project Task Quality Review` and click **Install**.

### Manual Installation
1. Copy the `project_task_quality_review` folder to your Odoo `addons` path.
2. Restart the Odoo server.
3. Update the Apps list and install the module.

## Workflow Guide
1. **Setup Project**: In the Project settings, select a **Quality Inspector**.
2. **Setup Stages**: Ensure your project has stages named exactly **Ready for Review** and **Done**.
3. **Execution**:
   - Move a task to **Ready for Review**. The Inspector will be added to the task's assignees.
   - The Inspector clicks the **Mark Review Passed** button on the task.
   - Only after this button is clicked can the task be moved to the **Done** stage.

## Repository
URL: `https://github.com/<your-github-username>/project_task_quality_review`
