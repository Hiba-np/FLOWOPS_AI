from rest_framework import serializers
from audit_logs.models import AuditLog


class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = '__all__'
        read_only_fields = [ 'id', 'user', 'action','module', 'description', 'ip_address', 'created_at',]