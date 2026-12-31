from django.contrib import admin
from .models import Book, Student, Course


# Assessment 5 - Register Student Model with Custom Admin Configuration
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'email', 'course')
    search_fields = ('name', 'email')


# Assessment 5 - Register Course Model with Custom Admin Configuration
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'course_name', 'duration')
    search_fields = ('course_name',)


# Assessment 5 - Register Book Model with Custom Admin Configuration
# Configure list_display, search_fields and list_filter
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'price')
    search_fields = ('title', 'author')
    list_filter = ('author',)