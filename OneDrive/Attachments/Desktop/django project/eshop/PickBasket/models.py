from django.db import models


# Create your models here.
class Member(models.Model):
    item = models.CharField(max_length=100)
    price= models.IntegerField(max_length=10)
    quantiy=models.IntegerField(max_length=10)