from django.urls import path
from analytics.views import WorkflowStatisticsView,TaskStatisticsView,ApprovalStatisticsView,ResourceStatisticsView,EmployeePerformanceView,DepartmentPerformanceView

urlpatterns = [
    path( 'workflows/',  WorkflowStatisticsView.as_view(), name='workflow_statistics' ),
    path( 'tasks/', TaskStatisticsView.as_view(), name='task_statistics'),
    path( 'approvals/', ApprovalStatisticsView.as_view(), name='approval_statistics'),
    path( 'resources/', ResourceStatisticsView.as_view(),name='resource_statistics'),
    path( 'employees/', EmployeePerformanceView.as_view(), name='employee_performance'),
    path( 'departments/', DepartmentPerformanceView.as_view(), name='department_performance'),
]