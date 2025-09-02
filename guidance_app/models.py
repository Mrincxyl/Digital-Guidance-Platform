from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(null=True)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')], null=True)
    academic_interests = models.TextField(null=True)  # e.g., "Science, Math"

    def __str__(self):
        return self.user.username

class College(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=100)  # e.g., "Delhi"
    programs_offered = models.TextField()  # e.g., "B.Sc., B.A."
    cut_off = models.FloatField(null=True)  # e.g., 85.0
    facilities = models.TextField(null=True)  # e.g., "Hostel, Lab"

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=100)  # e.g., "B.Sc. Physics"
    stream = models.CharField(max_length=50, choices=[('Science', 'Science'), ('Arts', 'Arts'), ('Commerce', 'Commerce')])
    career_paths = models.TextField()  # e.g., "Jobs: Engineer, Teacher; Exams: UPSC"

    def __str__(self):
        return self.name

class TimelineEvent(models.Model):
    event_name = models.CharField(max_length=200)  # e.g., "Admission Deadline"
    date = models.DateField()
    description = models.TextField()

    def __str__(self):
        return self.event_name