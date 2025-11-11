from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    USER_TYPES = (
        ('admin', 'Admin'),
        ('stockmanager', 'Stockmanager'),
        ('spoc', 'Spoc'),
        ('staff', 'Staff'),
    )
    usertype = models.CharField(max_length=20, choices=USER_TYPES, default='staff')
    name = models.CharField(max_length=150, null=True, blank=True)
    contactno = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    # updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.username} - {self.usertype}"