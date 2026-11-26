from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    pass

class Doctor(User):
    phone=models.CharField(max_length=8)
    licence_number = models.CharField(max_length=6,unique=True)
    speciality = models.ManyToManyField('Speciality', related_name='doctors')

class Patient(models.Model):
    phone=models.CharField(max_length=8)
    birth_date=models.DateField()
    national_id=models.CharField(max_length=8,unique=True)



class Speciality(models.Model):
    name = models.CharField(max_length=100)
