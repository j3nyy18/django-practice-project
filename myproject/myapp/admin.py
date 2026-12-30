from django.contrib import admin
from .models import Book, Student, Course

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'age', 'email', 'course')
    search_fields = ('name','email')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id','course_name', 'duration')
    search_fields = ('course_name',)
    


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'price')
    search_fields = ('title', 'author')
    list_filter = ('author',)