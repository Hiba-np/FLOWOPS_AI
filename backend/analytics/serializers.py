from rest_framework import serializers


class WorkflowStatisticsSerializer(serializers.Serializer):
    total_workflows = serializers.IntegerField()
    draft_workflows = serializers.IntegerField()
    active_workflows = serializers.IntegerField()
    completed_workflows = serializers.IntegerField()
    cancelled_workflows = serializers.IntegerField()


class TaskStatisticsSerializer(serializers.Serializer):
    total_tasks = serializers.IntegerField()
    todo_tasks = serializers.IntegerField()
    in_progress_tasks = serializers.IntegerField()
    review_tasks = serializers.IntegerField()
    completed_tasks = serializers.IntegerField()
    low_priority_tasks = serializers.IntegerField()
    medium_priority_tasks = serializers.IntegerField()
    high_priority_tasks = serializers.IntegerField()
    urgent_priority_tasks = serializers.IntegerField()


class ApprovalStatisticsSerializer(serializers.Serializer):
    total_requests = serializers.IntegerField()
    pending_requests = serializers.IntegerField()
    approved_requests = serializers.IntegerField()
    rejected_requests = serializers.IntegerField()


class ResourceStatisticsSerializer(serializers.Serializer):
    total_resources = serializers.IntegerField()
    total_quantity = serializers.IntegerField()
    available_quantity = serializers.IntegerField()
    allocated_quantity = serializers.IntegerField()


class EmployeePerformanceSerializer(serializers.Serializer):
    employee_id = serializers.IntegerField()
    username = serializers.CharField()
    total_assigned_tasks = serializers.IntegerField()
    completed_tasks = serializers.IntegerField()
    pending_tasks = serializers.IntegerField()


class DepartmentPerformanceSerializer(serializers.Serializer):
    department_id = serializers.IntegerField()
    department_name = serializers.CharField()
    total_workflows = serializers.IntegerField()
    active_workflows = serializers.IntegerField()
    completed_workflows = serializers.IntegerField()
    total_tasks = serializers.IntegerField()
    completed_tasks = serializers.IntegerField()