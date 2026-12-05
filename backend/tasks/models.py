from django.db import models
from workflows.models import Workflow
from accounts.models import User

# Create your models here.


class Task(models.Model):

    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('URGENT', 'Urgent'),
    ]

    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('IN_PROGRESS', 'In Progress'),
        ('REVIEW', 'Review'),
        ('COMPLETED', 'Completed'),
    ]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    workflow = models.ForeignKey(  Workflow,  on_delete=models.CASCADE, related_name='tasks' )
    assigned_to = models.ForeignKey(  User, on_delete=models.SET_NULL,  null=True,  blank=True,related_name='assigned_tasks' )
    created_by = models.ForeignKey( User, on_delete=models.SET_NULL, null=True, related_name='created_tasks'   )
    priority = models.CharField(  max_length=20,  choices=PRIORITY_CHOICES,  default='MEDIUM')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,  default='TODO')
    start_date = models.DateField(blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title