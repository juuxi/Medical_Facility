from django.db import models

from datetime import datetime

class Doctors(models.Model):
    full_name = models.TextField()
    
    def __str__(self):
        return self.full_name


class Patients(models.Model):
    full_name = models.TextField()

    def __str__(self):
        return self.full_name


class Medications(models.Model):
    name = models.TextField(),
    usage_method = models.TextField(default="Method")
    description = models.TextField(default="Descr")
    side_effects = models.TextField(default="Side")
    
    def __str__(self):
        return self.name


class Prescriptions(models.Model):
    name = models.TextField()
    
    def __str__(self):
        return self.name


class Symptoms(models.Model):
    name = models.TextField()
    
    def __str__(self):
        return self.name


class Appointments(models.Model):
    patient_id = models.ForeignKey(
        Patients,
        default=1,
        on_delete=models.CASCADE,
        verbose_name="Пациент",
    )
    doctor_id = models.ForeignKey(
        Doctors,
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Врач",
    )
    date_time = models.DateTimeField(
        default=datetime.now(), 
        verbose_name="Дата и время",
    )
    location = models.TextField(
        default="Кабинет 1",
        verbose_name="Место",
    )
    symptom_id = models.ManyToManyField(
        Symptoms,
        null=True,
        verbose_name="Симптом",
    )
    diagnosis = models.TextField(),
    prescription_id = models.ManyToManyField(
        Prescriptions,
        null=True,
        verbose_name="Предписание",
    )
    
    def __str__(self):
        return self.date_time
