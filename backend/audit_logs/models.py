from django.db import models
from accounts.models import User

# Create your models here.


class AuditLog(models.Model):

    ACTION_CHOICES = [
        ('CREATE', 'Create'),
        ('UPDATE', 'Update'),
        ('DELETE', 'Delete'),
        ('LOGIN', 'Login'),
        ('LOGOUT', 'Logout'),
        ('APPROVE', 'Approve'),
        ('REJECT', 'Reject'),
        ('OTHER', 'Other'),
    ]
    user = models.ForeignKey( User, on_delete=models.SET_NULL, null=True, blank=True, related_name='audit_logs' )
    action = models.CharField(  max_length=20, choices=ACTION_CHOICES )
    module = models.CharField(max_length=100)
    description = models.TextField()
    ip_address = models.GenericIPAddressField( blank=True, null=True   )
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user} - {self.action} - {self.module}"