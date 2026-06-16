from django.db import models

class Event(models.Model):
    EventName = models.CharField(max_length=100)
    date = models.DateField()
    location = models.CharField(max_length=200)
    category = models.TextField()

# Create your models here.
