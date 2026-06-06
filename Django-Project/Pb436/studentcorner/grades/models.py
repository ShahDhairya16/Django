from django.db import models


class Marksheet(models.Model):
    student_name = models.CharField(max_length=100)
    roll_no = models.IntegerField()
    semester= models.IntegerField()
    date = models.DateField()
    spi = models.FloatField()
# Create your models here.
