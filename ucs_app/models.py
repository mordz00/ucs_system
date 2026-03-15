from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('admin', 'Admin'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')

    def __str__(self):
        return f"{self.user.username} - {self.role}"

class Workshop(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} ({self.date})"
    
class Registration(models.Model):
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE)
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=50)
    email = models.EmailField()
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.workshop.title}"
    
class MembershipApplication(models.Model):
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=50)
    email = models.EmailField()
    date_applied = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.email} - {self.course} ({self.year_level})"