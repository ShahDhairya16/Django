from django.db import models

class Student(models.Model):
    ID = models.IntegerField(primary_key=True)
    stuid = models.CharField(max_length=20)
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=20)
    result = models.CharField(max_length=20)
    
# Create your models here.
