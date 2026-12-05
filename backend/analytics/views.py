from django.shortcuts import render
from django.db import models
from django.db.models import Count
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from workflows.models import Workflow
from tasks.models import Task
from analytics.serializers import TaskStatisticsSerializer
from analytics.serializers import WorkflowStatisticsSerializer
from approvals.models import ApprovalRequest
from analytics.serializers import ApprovalStatisticsSerializer
from resources.models import Resource
from analytics.serializers import ResourceStatisticsSerializer
from accounts.models import User
from analytics.serializers import EmployeePerformanceSerializer
from departments.models import Department
from analytics.serializers import DepartmentPerformanceSerializer

# Create your views here.


class WorkflowStatisticsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        statistics = Workflow.objects.aggregate(
            total_workflows=Count('id'),
            draft_workflows=Count('id', filter=models.Q(status='DRAFT')),
            active_workflows=Count('id', filter=models.Q(status='ACTIVE')),
            completed_workflows=Count('id', filter=models.Q(status='COMPLETED')),
            cancelled_workflows=Count('id', filter=models.Q(status='CANCELLED')),
        )
        serializer = WorkflowStatisticsSerializer(statistics)
        return Response(serializer.data)


class TaskStatisticsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        statistics = Task.objects.aggregate(
            total_tasks=Count('id'),
            todo_tasks=Count(
                'id',
                filter=models.Q(status='TODO')
            ),
            in_progress_tasks=Count(
                'id',
                filter=models.Q(status='IN_PROGRESS')
            ),
            review_tasks=Count(
                'id',
                filter=models.Q(status='REVIEW')
            ),
            completed_tasks=Count(
                'id',
                filter=models.Q(status='COMPLETED')
            ),
            low_priority_tasks=Count(
                'id',
                filter=models.Q(priority='LOW')
            ),
            medium_priority_tasks=Count(
                'id',
                filter=models.Q(priority='MEDIUM')
            ),
            high_priority_tasks=Count(
                'id',
                filter=models.Q(priority='HIGH')
            ),
            urgent_priority_tasks=Count(
                'id',
            filter=models.Q(priority='URGENT')
            ),
        )
        serializer = TaskStatisticsSerializer(statistics)
        return Response(serializer.data)


class ApprovalStatisticsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        statistics = ApprovalRequest.objects.aggregate(
            total_requests=Count('id'),
            pending_requests=Count(
                'id',
                filter=models.Q(status='PENDING')
            ),
            approved_requests=Count(
                'id',
                filter=models.Q(status='APPROVED')
            ),
            rejected_requests=Count(
                'id',
                filter=models.Q(status='REJECTED')
            ),
        )
        serializer = ApprovalStatisticsSerializer(statistics)
        return Response(serializer.data)


class ResourceStatisticsView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        statistics = Resource.objects.aggregate(
            total_resources=Count('id'),
            total_quantity=models.Sum('quantity'),
            available_quantity=models.Sum('available_quantity'),
        )
        statistics['total_quantity'] = (
            statistics['total_quantity'] or 0
        )
        statistics['available_quantity'] = (
            statistics['available_quantity'] or 0
        )
        statistics['allocated_quantity'] = (
            statistics['total_quantity']
            - statistics['available_quantity']
        )
        serializer = ResourceStatisticsSerializer(statistics)
        return Response(serializer.data)


class EmployeePerformanceView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        employees = User.objects.filter(
            role='EMPLOYEE'
        ).annotate(
            employee_id=models.F('id'),
            total_assigned_tasks=Count(
                'assigned_tasks'
            ),
            completed_tasks=Count(
                'assigned_tasks',
                filter=models.Q(
                    assigned_tasks__status='COMPLETED'
                )
            ),
            pending_tasks=Count(
                'assigned_tasks',
                filter=~models.Q(
                    assigned_tasks__status='COMPLETED'
                )
            ),
        )
        serializer = EmployeePerformanceSerializer(
            employees,
            many=True
        )
        return Response(serializer.data)


class DepartmentPerformanceView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        departments = Department.objects.annotate(
            department_id=models.F('id'),
            department_name=models.F('name'),
            total_workflows=Count(
                'workflows',
                distinct=True
            ),
            active_workflows=Count(
                'workflows',
                filter=models.Q(workflows__status='ACTIVE'),
                distinct=True
            ),
            completed_workflows=Count(
                'workflows',
                filter=models.Q(workflows__status='COMPLETED'),
                distinct=True
            ),
            total_tasks=Count(
                'workflows__tasks',
                distinct=True
            ),
            completed_tasks=Count(
                'workflows__tasks',
                filter=models.Q(workflows__tasks__status='COMPLETED'),
                distinct=True
            ),
        )
        serializer = DepartmentPerformanceSerializer(
            departments,
            many=True
        )
        return Response(serializer.data)