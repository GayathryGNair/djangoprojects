from django.db import models

class School(models.Model):
    name=models.CharField(max_length=30)
    principal=models.CharField(max_length=30)
    location=models.CharField(max_length=30)

from django.contrib.auth.models import User
class Student(models.Model):
    name=models.CharField(max_length=30)
    age=models.IntegerField()
    place=models.CharField(max_length=30)
    school=models.ForeignKey(School,on_delete=models.CASCADE)
    user=models.OneToOneField(User,on_delete=models.CASCADE)