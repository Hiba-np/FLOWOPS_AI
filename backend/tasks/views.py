from django.shortcuts import render
from rest_framework.generics import *
from rest_framework.permissions import IsAuthenticated
from tasks.models import Task
from tasks.serializers import TaskSerializer
from audit_logs.utils import create_audit_log
# Create your views here.



class TaskListCreateView(ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        task = serializer.save(created_by=self.request.user)
        
        create_audit_log(
            user=self.request.user,
            action='CREATE',
            module='TASKS',
            description=f"Created task: {task.title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )


  
class TaskDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    def perform_update(self, serializer):
        task = serializer.save()
        create_audit_log(
            user=self.request.user,
            action='UPDATE',
            module='TASKS',
            description=f"Updated task: {task.title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )
    def perform_destroy(self, instance):
        task_title = instance.title
        create_audit_log(
            user=self.request.user,
            action='DELETE',
            module='TASKS',
            description=f"Deleted task: {task_title}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )
        instance.delete()