from django.db import models

# Create your models here.
class Status(models.TextChoices):
    Pending = 'Pending','Pending'
    Confirmed = 'Confirmed','Confirmed'
    Cancelled = 'Cancelled','Cancelled'


class Appointment(models.Model):
    reason = models.TextField()
    duration_minutes = models.DurationField()
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(choices=Status.choices,max_length=10,default=Status.Pending)
    doctor = models.ForeignKey("AccountApp.Doctor",on_delete=models.CASCADE,null=True)
    patient = models.ForeignKey("AccountApp.Patient",on_delete=models.CASCADE,null=True)