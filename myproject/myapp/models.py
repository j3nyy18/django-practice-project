from django.db import models


class Course(models.Model):
    course_name = models.CharField(max_length=100)
    duration = models.IntegerField()

    def __str__(self):
        return self.course_name

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='students')

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField(default="")

    def __str__(self):
        return self.title