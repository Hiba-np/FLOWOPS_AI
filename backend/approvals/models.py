from django.db import models
from accounts.models import User
from workflows.models import Workflow
# Create your models here.


class ApprovalRequest(models.Model):
    REQUEST_TYPE_CHOICES = [
        ('LEAVE', 'Leave Request'),
        ('RESOURCE', 'Resource Request'),
    ]

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]
    request_type = models.CharField( max_length=20, choices=REQUEST_TYPE_CHOICES )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    requested_by = models.ForeignKey( User,  on_delete=models.SET_NULL, null=True, related_name='submitted_requests'  )
    approver = models.ForeignKey(  User, on_delete=models.SET_NULL, null=True,  blank=True, related_name='approval_requests'  )
    workflow = models.ForeignKey(  Workflow, on_delete=models.SET_NULL, null=True,  blank=True,  related_name='approval_requests' )
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField( max_length=20, choices=STATUS_CHOICES,  default='PENDING' )
    review_comment = models.TextField(blank=True, null=True)
    reviewed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.title} - {self.status}"