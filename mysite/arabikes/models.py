from django.db import models

# Create your models here.
class custumer(models.Model):
    name =models.CharField(max_length=100)
    contact=models.IntegerField()
    email = models.EmailField(max_length=255, unique=True, null=True, blank=True)
    password = models.CharField(max_length=128, null=True, blank=True)

def __str__(self):
    return self.namep
    

class booking(models.Model):
    bikename=models.CharField(max_length=100)
    custumername=models.CharField(max_length=100)
    photo = models.FileField(upload_to='images',default="0")

class Bike(models.Model):
    name =models.CharField(max_length=100)
    price_per_day = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='bikes/')

