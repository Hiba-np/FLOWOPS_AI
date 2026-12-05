from django.utils import timezone

from workflows.models import Workflow


def get_workflow_analysis_context(user):

    today = timezone.localdate()

    # Admin can analyse all workflows
    if user.role == 'ADMIN':
        workflows = Workflow.objects.all()

    # Manager can analyse workflows assigned to them
    elif user.role == 'MANAGER':
        workflows = Workflow.objects.filter(
            assigned_manager=user
        )

    # Employee can analyse workflows containing their assigned tasks
    else:
        workflows = Workflow.objects.filter(
            tasks__assigned_to=user
        ).distinct()

    workflows = workflows.prefetch_related(
        'tasks',
        'tasks__assigned_to'
    ).order_by('due_date')

    context = f"""
    FLOWOPS AI WORKFLOW RISK ANALYSIS

    Analysis date: {today}
    """

    for workflow in workflows:

        tasks = workflow.tasks.all()

        if user.role == 'EMPLOYEE':
            tasks = tasks.filter(assigned_to=user)

        total_tasks = tasks.count()

        pending_tasks = tasks.exclude(
            status='COMPLETED'
        )

        urgent_tasks = tasks.filter(
            priority='URGENT'
        ).exclude(
            status='COMPLETED'
        )

        overdue_tasks = pending_tasks.filter(
            due_date__lt=today
        )

        workflow_overdue = (
            workflow.due_date is not None
            and workflow.due_date < today
            and workflow.status not in ['COMPLETED', 'CANCELLED']
        )

        context += f"""
        WORKFLOW: {workflow.title}

        Description: {workflow.description}
        Status: {workflow.status}
        Start date: {workflow.start_date}
        Due date: {workflow.due_date}

        Total tasks: {total_tasks}
        Pending tasks: {pending_tasks.count()}
        Urgent tasks: {urgent_tasks.count()}
        Overdue tasks: {overdue_tasks.count()}

        Workflow deadline missed: {workflow_overdue}
        """

    if not workflows.exists():
        context += "\nNo workflows are available for this user."

    return context