{
    'name': 'Project Task Quality Review',
    'version': '1.0',
    'category': 'Project',
    'summary': 'Add a quality review step to project tasks',
    'description': """
        This module implements a Task Quality Review workflow:
        - Designated Quality Inspector for each Project.
        - Auto-assignment of tasks to Inspector when they reach 'Ready for Review'.
        - Quality review check before marking a task as Done.
    """,
    'author': 'Minh Quy',
    'depends': ['project'],
    'data': [
        'views/project_project_views.xml',
        'views/project_task_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
