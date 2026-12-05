from django.db import models
from accounts.models import User

# Create your models here.



class Notification(models.Model):

    NOTIFICATION_TYPE_CHOICES = [
        ('TASK', 'Task Notification'),
        ('WORKFLOW', 'Workflow Notification'),
        ('APPROVAL', 'Approval Notification'),
        ('RESOURCE', 'Resource Notification'),
        ('SYSTEM', 'System Notification'),
    ]
    recipient = models.ForeignKey( User,on_delete=models.CASCADE, related_name='notifications' )
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField( max_length=20, choices=NOTIFICATION_TYPE_CHOICES, default='SYSTEM')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.title} - {self.recipient.username}"