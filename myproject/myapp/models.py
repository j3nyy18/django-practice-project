from django.db import models


# Assessment 2  Question 1 - Create Course Model
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    duration = models.IntegerField()

    def __str__(self):
        return self.course_name


# Assessment 2  Question 1 - Create Student Model
# Establish ForeignKey Relationship Between Student and Course
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )

    def __str__(self):
        return self.name

# Assessment 3 - Create Book Model for Book Management
class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField(default="")

    def __str__(self):
        return self.title