from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

ROLE_CHOICES = (
    ('teacher', 'Teacher'),
    ('parent', 'Parent'),
    ('admin', 'Admin'),
)

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=20, blank=True, null=True)

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    grade = models.CharField(max_length=20, blank=True)
    parents = models.ManyToManyField(User, related_name='children', limit_choices_to={'profile__role': 'parent'})
    teachers = models.ManyToManyField(User, related_name='students_taught', limit_choices_to={'profile__role': 'teacher'})

class Conversation(models.Model):
    title = models.CharField(max_length=255, blank=True)
    participants = models.ManyToManyField(User, related_name='conversations')
    created_at = models.DateTimeField(default=timezone.now)

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

class Announcement(models.Model):
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=200)
    body = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

class Meeting(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meetings_as_teacher')
    parent = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meetings_as_parent')
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    scheduled_time = models.DateTimeField()
    status = models.CharField(max_length=20, choices=(('proposed','Proposed'),('accepted','Accepted'),('rejected','Rejected')), default='proposed')
    created_at = models.DateTimeField(default=timezone.now)
