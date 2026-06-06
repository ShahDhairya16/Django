from django.db import models

class Music(models.Model):
    name = models.CharField(max_length=100)
    artist = models.CharField(max_length=100)
    year = models.IntegerField()
# Create your models here.
