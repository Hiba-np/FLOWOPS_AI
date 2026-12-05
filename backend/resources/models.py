from django.db import models
from accounts.models import User
# Create your models here.

class Resource(models.Model):
    CATEGORY_CHOICES = [
        ('EQUIPMENT', 'Equipment'),
        ('ROOM', 'Meeting Room'),
        ('SOFTWARE', 'Software'),
        ('OTHER', 'Other'),
    ]
    name = models.CharField(max_length=200)
    category = models.CharField(  max_length=20, choices=CATEGORY_CHOICES )
    description = models.TextField( blank=True, null=True )
    quantity = models.PositiveIntegerField(default=1)
    available_quantity = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name


class ResourceAllocation(models.Model):
    STATUS_CHOICES = [
        ('ALLOCATED', 'Allocated'),
        ('RETURNED', 'Returned'),
    ]
    resource = models.ForeignKey(  Resource, on_delete=models.CASCADE,related_name='allocations' )
    employee = models.ForeignKey( User, on_delete=models.CASCADE, related_name='resource_allocations'  )
    quantity = models.PositiveIntegerField(default=1)
    status = models.CharField(   max_length=20, choices=STATUS_CHOICES, default='ALLOCATED' )
    allocated_at = models.DateTimeField(auto_now_add=True)
    returned_at = models.DateTimeField( blank=True, null=True )
    def __str__(self):
        return f"{self.resource.name} - {self.employee.username}"