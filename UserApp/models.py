from django.db import models
from django.contrib.auth.models import User
import uuid

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True, null=True)
# class Service_Booking(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     full_name = models.CharField(max_length=100)
#     phone = models.CharField(max_length=15)
#     email = models.EmailField()
#     street_address = models.TextField()
#     city = models.CharField(max_length=100)
#     zipcode = models.CharField(max_length=10)
#     service = models.CharField(max_length=100)
#     date = models.DateField()
#     time = models.TimeField()
#     Delivery_mode = models.CharField(max_length=10,choices=[('Normal', 'Normal'),('Express', 'Express')],default='null')#→ value stored in the database→ value shown in forms
#     order_id=models.UUIDField(default=uuid.uuid4,editable=False,unique=True)


class Service_Booking(models.Model):

    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    street_address = models.TextField()
    city = models.CharField(max_length=100)
    zipcode = models.CharField(max_length=10)
    service = models.CharField(max_length=100)
    size = models.CharField(max_length=20, choices=[
            ('small', 'Small'),
            ('large', 'Large'),
            ('others', 'Others')
        ]
    )
    date = models.DateField()
    time = models.CharField(max_length=50)
    Delivery_mode = models.CharField(max_length=10, choices=[('Normal', 'Normal'), ('Express', 'Express')],
        default='Normal'
    )
    order_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

class Message(models.Model):
    # user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name=models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()


class Order(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.IntegerField()

    # ✅ Stripe fields
    stripe_payment_intent = models.CharField(max_length=255, null=True, blank=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
