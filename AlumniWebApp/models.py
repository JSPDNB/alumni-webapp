from django.db import models
from django.contrib.auth.hashers import make_password

BATCH_YEAR_CHOICES = [(str(year), str(year)) for year in range(2000, 2027)]

class Alumni(models.Model):
    SEX_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    CIVIL_STATUS_CHOICES = [
        ('Single', 'Single'),
        ('Married', 'Married'),
        ('Widowed', 'Widowed'),
        ('Separated', 'Separated'),
    ]

    JOB_STATUS_CHOICES = [
        ('Employed', 'Employed'),
        ('Unemployed', 'Unemployed'),
        ('Student', 'Student'),
    ]

    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)
    address = models.TextField()
    birthdate = models.DateField()
    contact_number = models.CharField(max_length=11)
    sex = models.CharField(max_length=10, choices=SEX_CHOICES)
    civil_status = models.CharField(max_length=15, choices=CIVIL_STATUS_CHOICES)
    program = models.CharField(max_length=200)
    batch_year = models.CharField(max_length=4, choices=BATCH_YEAR_CHOICES)
    job_status = models.CharField(max_length=20, choices=JOB_STATUS_CHOICES)
    industry = models.CharField(max_length=100, blank=True)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=100, blank=True)
    password = models.CharField(max_length=100)
    agreed_terms = models.BooleanField(default=False)

    def __str__(self):
        return self.email

class GraduatedList(models.Model):
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100)
    program = models.CharField(max_length=100)
    birthdate = models.DateField()
    batch_year = models.IntegerField()

    class Meta:
        db_table = 'graduated_list'

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.batch_year})"
