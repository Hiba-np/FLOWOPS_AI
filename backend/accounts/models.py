from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class User(AbstractUser):
    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('MANAGER', 'Manager'),
        ('EMPLOYEE', 'Employee'),
    ]
    email = models.EmailField(unique=True)
    role = models.CharField( max_length=20,choices=ROLE_CHOICES,default='EMPLOYEE')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    profile_picture = models.ImageField( upload_to='profile_pictures/', blank=True, null=True )
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.username} - {self.role}"