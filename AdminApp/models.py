from django.db import models
from cloudinary.models import CloudinaryField

class Services(models.Model):
    service_type = models.CharField(max_length=150)
    description = models.TextField()
    photo = CloudinaryField("image",blank=True, null=True)
    features = models.JSONField(default=list, blank=True)
    ideal_for = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    estimated_time = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.service_type