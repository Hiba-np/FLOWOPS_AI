from django.db.models import Count, Sum,Q
from workflows.models import Workflow
from tasks.models import Task
from approvals.models import ApprovalRequest
from resources.models import Resource
from departments.models import Department


def get_operations_context():

    # Workflow statistics
    workflow_stats = Workflow.objects.aggregate(
        total=Count('id'),
        active=Count('id', filter=__import__('django').db.models.Q(status='ACTIVE')),
        completed=Count('id', filter=__import__('django').db.models.Q(status='COMPLETED')),
        draft=Count('id', filter=__import__('django').db.models.Q(status='DRAFT')),
    )

    # Task statistics
    task_stats = Task.objects.aggregate(
        total=Count('id'),
        todo=Count('id', filter=__import__('django').db.models.Q(status='TODO')),
        in_progress=Count('id', filter=__import__('django').db.models.Q(status='IN_PROGRESS')),
        review=Count('id', filter=__import__('django').db.models.Q(status='REVIEW')),
        completed=Count('id', filter=__import__('django').db.models.Q(status='COMPLETED')),
        urgent=Count('id', filter=__import__('django').db.models.Q(priority='URGENT')),
    )

    # Approval statistics
    approval_stats = ApprovalRequest.objects.aggregate(
        total=Count('id'),
        pending=Count('id', filter=__import__('django').db.models.Q(status='PENDING')),
        approved=Count('id', filter=__import__('django').db.models.Q(status='APPROVED')),
        rejected=Count('id', filter=__import__('django').db.models.Q(status='REJECTED')),
    )

    # Resource statistics
    resource_stats = Resource.objects.aggregate(
        total_resources=Count('id'),
        total_quantity=Sum('quantity'),
        available_quantity=Sum('available_quantity'),
    )

    total_quantity = resource_stats['total_quantity'] or 0
    available_quantity = resource_stats['available_quantity'] or 0

    allocated_quantity = total_quantity - available_quantity

    # Department statistics
    total_departments = Department.objects.count()

    context = f"""
    FLOWOPS AI OPERATIONAL DATABASE INFORMATION

    WORKFLOWS:
    Total workflows: {workflow_stats['total']}
    Active workflows: {workflow_stats['active']}
    Completed workflows: {workflow_stats['completed']}
    Draft workflows: {workflow_stats['draft']}

    TASKS:
    Total tasks: {task_stats['total']}
    To-do tasks: {task_stats['todo']}
    In-progress tasks: {task_stats['in_progress']}
    Tasks under review: {task_stats['review']}
    Completed tasks: {task_stats['completed']}
    Urgent tasks: {task_stats['urgent']}

    APPROVAL REQUESTS:
    Total requests: {approval_stats['total']}
    Pending requests: {approval_stats['pending']}
    Approved requests: {approval_stats['approved']}
    Rejected requests: {approval_stats['rejected']}

    RESOURCES:
    Total resource types: {resource_stats['total_resources']}
    Total quantity: {total_quantity}
    Available quantity: {available_quantity}
    Allocated quantity: {allocated_quantity}

    DEPARTMENTS:
    Total departments: {total_departments}
    """

    return context