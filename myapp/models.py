from django.db import models

# Create your models here.
class Restaurent(models.Model):
    name = models.CharField(max_length=50)
    specialization = models.CharField(max_length=40)
    address = models.CharField(max_length=70)
    website = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15)
    