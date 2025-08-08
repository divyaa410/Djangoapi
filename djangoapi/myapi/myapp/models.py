from django.db import models
# Create your models here.
class Student(models.Model):
    stuid=models.IntegerField()
    rollno=models.CharField(max_length=10)
    name=models.CharField(max_length=50)
    dept=models.CharField(max_length=10)
    address=models.TextField()
    def __str__(self):
        return self.stuid
class User(models.Model):
    userid=models.IntegerField()
    name=models.CharField(max_length=50)
    address=models.TextField()
    def __str__(self):
        return self.userid
class Product(models.Model):
    proid=models.IntegerField()
    proname=models.CharField(max_length=50)
    proprice=models.IntegerField()
    def __str__(self):
        return self.proid



