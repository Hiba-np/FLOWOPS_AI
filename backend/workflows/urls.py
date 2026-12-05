from django.urls import path
from workflows.views import WorkflowListCreateView, WorkflowDetailView

urlpatterns = [
    path('', WorkflowListCreateView.as_view(), name='workflow_list_create'),
    path('<int:pk>/', WorkflowDetailView.as_view(), name='workflow_detail'),
]