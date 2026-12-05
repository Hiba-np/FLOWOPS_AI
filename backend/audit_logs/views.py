from django.shortcuts import render
from rest_framework.generics import *
from rest_framework.permissions import IsAdminUser
from audit_logs.models import AuditLog
from audit_logs.serializers import AuditLogSerializer
# Create your views here.



class AuditLogListView(ListAPIView):
    queryset = AuditLog.objects.all().order_by('-created_at')
    serializer_class = AuditLogSerializer
    permission_classes = [IsAdminUser]


class AuditLogDetailView(RetrieveAPIView):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
    permission_classes = [IsAdminUser]