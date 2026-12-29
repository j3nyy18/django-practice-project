from django.urls import path
from . import views
from .views import BookListView, BookCreateView

urlpatterns = [
    path('', views.home, name='home'),

    path('student/<int:student_id>/', views.student_detail, name='student_detail'),
    path('students/', views.student_list, name='student_list'),
    path('books/', BookListView.as_view(), name='book_list'),
    path('books/add/', BookCreateView.as_view(), name='book_create'),
]