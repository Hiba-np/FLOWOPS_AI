from django.shortcuts import render
from rest_framework.generics import *
from rest_framework.permissions import IsAuthenticated
from .models import Workflow
from .serializers import WorkflowSerializer
from audit_logs.utils import create_audit_log


# Create your views here.

class WorkflowListCreateView(ListCreateAPIView):
    queryset = Workflow.objects.all()
    serializer_class = WorkflowSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        workflow = serializer.save(created_by=self.request.user)
        create_audit_log(
            user=self.request.user,
            action='CREATE',
            module='WORKFLOWS',
            description=f"Created workflow: {workflow.title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )


class WorkflowDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Workflow.objects.all()
    serializer_class = WorkflowSerializer
    permission_classes = [IsAuthenticated]
    def perform_update(self, serializer):
        workflow = serializer.save()
        create_audit_log(
            user=self.request.user,
            action='UPDATE',
            module='WORKFLOWS',
            description=f"Updated workflow: {workflow.title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )
    def perform_destroy(self, instance):
        workflow_title = instance.title
        create_audit_log(
            user=self.request.user,
            action='DELETE',
            module='WORKFLOWS',
            description=f"Deleted workflow: {workflow_title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )
        instance.delete()
    
    