from django.urls import path
from . import views

urlpatterns = [

    # Assessment: 1  Question: 1  Basic URL Routing
    path('', views.home, name='home'),

    # Assessment: 1  Question: 2  Dynamic URL Routing
    path('student/<int:student_id>/', views.student_detail, name='student_detail'),

    # Assessment: 5  Question: 3  Login Protected Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Assessment: 2  Question: 2  Filter Records Using Django ORM
    path('students/adults/', views.adult_students, name='adult_students'),

    # Assessment: 2  Question: 3  Q Object Filtering
    path('students/filter/', views.filtered_students, name='filtered_students'),

    # Assessment: 2  Question: 4 Aggregate Average Age
    path('students/average-age/', views.student_average_age, name='student_average_age'),

    # Assessment: 3  Question: 1  Function-Based View
    path('books/fbv/', views.book_list_fbv, name='book_list_fbv'),

    # Assessment: 3  Question: 2  Class-Based ListView
    path('books/', views.BookListView.as_view(), name='book_list'),

    # Assessment: 3 Question: 3  Class-Based CreateView
    path('books/add/', views.BookCreateView.as_view(), name='book_create'),

    # Assessment: 4  Student and Course Management
    path('students/', views.StudentListView.as_view(), name='student_list'),
    path('students/add/', views.StudentCreateView.as_view(), name='student_create'),
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('courses/add/', views.CourseCreateView.as_view(), name='course_create'),

    # Assessment: 2  Question: 5  Student Aggregate Reports
    path('reports/', views.student_calculation, name='reports'),
]