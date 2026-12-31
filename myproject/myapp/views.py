from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Count, Sum, Avg, Max, Min

from .models import Book, Student, Course


# =====================================================
# Assessment 1: Project Setup, Architecture & Routing
# =====================================================

# Assessment 1: Basic URL Routing
def home(request):
    return HttpResponse("Testing!")


# Assessment 1: Dynamic Integer URL Routing
def student_detail(request, student_id):
    return HttpResponse(f"Student ID is: {student_id}")


# =====================================================
# Assessment 2: Models, Migrations & Django ORM
# =====================================================

# Assessment 2: Retrieve All Student Records
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {
        'students': students
    })


# Assessment 2: Filter Students Using filter(age__gte=18)
def adult_students(request):
    students = Student.objects.filter(age__gte=18)
    return render(request, 'student_list.html', {
        'students': students
    })


# Assessment 2: Filter Records Using Q Objects
def filtered_students(request):
    students = Student.objects.filter(
        Q(age__gte=18) | Q(name__startswith='A')
    )
    return render(request, 'student_list.html', {
        'students': students
    })


# Assessment 2: Calculate Average Age Using aggregate(Avg())
def student_average_age(request):
    result = Student.objects.aggregate(
        average_age=Avg('age')
    )
    return HttpResponse(
        f"Average Student Age: {result['average_age']}"
    )


# Assessment 2: Perform Aggregate Calculations
def student_calculation(request):
    result = Student.objects.aggregate(
        total_students=Count('id'),
        total_age=Sum('age'),
        average_age=Avg('age'),
        maximum_age=Max('age'),
        minimum_age=Min('age')
    )
    return render(request, 'calculation.html', {
        'result': result
    })


# =====================================================
# Assessment 3: Views, Forms & Class-Based Views
# =====================================================

# Assessment 3: Book List Using Function-Based View (FBV)
def book_list_fbv(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {
        'books': books,
        'total_books': books.count()
    })


# Assessment 3: Book List Using Generic ListView
class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

    # Assessment 3: Override get_context_data()
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_books'] = Book.objects.count()
        return context


# Assessment 3: Book Creation Using CreateView and reverse_lazy()
class BookCreateView(CreateView):
    model = Book
    fields = ['title', 'author', 'price']
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')


# =====================================================
# Assessment 4: Student and Course Management
# =====================================================

# Assessment 4: Display Student Records Using ListView
class StudentListView(ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'


# Assessment 4: Add Student Using CreateView
class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'age', 'email', 'course']
    template_name = 'student_form.html'
    success_url = reverse_lazy('student_list')


# Assessment 4: Display Course Records Using ListView
class CourseListView(ListView):
    model = Course
    template_name = 'course_list.html'
    context_object_name = 'courses'


# Assessment 4: Add Course Using CreateView
class CourseCreateView(CreateView):
    model = Course
    fields = ['course_name', 'duration']
    template_name = 'course_form.html'
    success_url = reverse_lazy('course_list')


# =====================================================
# Assessment 5: Admin Panel & Authentication
# =====================================================

# Assessment 5: Restrict Dashboard Access to Authenticated Users
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')