from django.shortcuts import render
from rest_framework.generics import *
from rest_framework.permissions import IsAuthenticated
from .models import Department
from .serializers import DepartmentSerializer
from audit_logs.utils import create_audit_log


# Create your views here.


class DepartmentListCreateView(ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        department = serializer.save()
        create_audit_log(
            user=self.request.user,
            action='CREATE',
            module='DEPARTMENTS',
            description=f"Created department: {department.name}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )


class DepartmentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]
    def perform_update(self, serializer):
        department = serializer.save()
        create_audit_log(
            user=self.request.user,
            action='UPDATE',
            module='DEPARTMENTS',
            description=f"Updated department: {department.name}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )
    def perform_destroy(self, instance):
        department_name = instance.name
        create_audit_log(
            user=self.request.user,
            action='DELETE',
            module='DEPARTMENTS',
            description=f"Deleted department: {department_name}",
            ip_address=self.request.META.get('REMOTE_ADDR')
        )

        instance.delete()