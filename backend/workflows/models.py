from django.db import models
from departments.models import Department
from accounts.models import User
# Create your models here.

class Workflow(models.Model):

    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    department = models.ForeignKey( Department, on_delete=models.SET_NULL, null=True, blank=True, related_name='workflows')
    created_by = models.ForeignKey( User, on_delete=models.SET_NULL,null=True, related_name='created_workflows')
    assigned_manager = models.ForeignKey( User, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_workflows' )
    status = models.CharField( max_length=20, choices=STATUS_CHOICES, default='DRAFT')
    start_date = models.DateField(blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title