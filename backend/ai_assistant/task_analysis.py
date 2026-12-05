from django.utils import timezone

from tasks.models import Task


def get_task_analysis_context(user):

    today = timezone.localdate()

    # Admin can analyse all tasks
    if user.role == 'ADMIN':
        tasks = Task.objects.all()

    # Manager can analyse tasks in their assigned workflows
    elif user.role == 'MANAGER':
        tasks = Task.objects.filter(
            workflow__assigned_manager=user
        )

    # Employee can analyse only their own assigned tasks
    else:
        tasks = Task.objects.filter(
            assigned_to=user
        )

    tasks = tasks.select_related(
        'assigned_to',
        'workflow'
    ).order_by('due_date')

    total_tasks = tasks.count()

    overdue_tasks = tasks.filter(
        due_date__lt=today
    ).exclude(status='COMPLETED')

    urgent_tasks = tasks.filter(
        priority='URGENT'
    ).exclude(status='COMPLETED')

    pending_tasks = tasks.exclude(
        status='COMPLETED'
    )

    context = f"""
    FLOWOPS AI TASK ANALYSIS

    Analysis date: {today}

    Total tasks: {total_tasks}

    Pending tasks: {pending_tasks.count()}

    Overdue tasks: {overdue_tasks.count()}

    Urgent tasks: {urgent_tasks.count()}

    TASK DETAILS:
    """

    for task in tasks:

        employee = (
            task.assigned_to.username
            if task.assigned_to
            else 'Unassigned'
        )

        context += f"""
        Task: {task.title}
        Assigned employee: {employee}
        Priority: {task.priority}
        Status: {task.status}
        Due date: {task.due_date}
        Workflow: {task.workflow.title}
        """

    return context