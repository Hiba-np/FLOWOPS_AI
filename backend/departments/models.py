from django.db import models
from accounts.models import User

# Create your models here.


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    head = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,blank=True, related_name='headed_departments')
    employees = models.ManyToManyField(User, blank=True, related_name='departments' )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name