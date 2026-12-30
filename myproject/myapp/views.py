from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import ListView, CreateView
from .models import Book, Student
from django.db.models import Q
from django.db.models import Count,Sum,Avg,Max,Min
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required



#1
def home(request):
    return HttpResponse("Testing!")

def student_detail(request, student_id):
    return HttpResponse(f"Student ID is: {student_id}")


#2
def student_list(request):
    students = Student.objects.all()

    return render(request, 'student_list.html', {
        'students': students
    })

def student_calculation(request):
     totals=Student.objects.aggregate(Count('name'))
     sums=Student.objects.aggregate(Sum('age'))
     avgs=Student.objects.aggregate(Avg('age'))
     maxs=Student.objects.aggregate(Max('age'))
     mins=Student.objects.aggregate(Min('age'))
     return render(request,'calculation.html',{'cou':totals,'su':sums,'av':avgs,'mx':maxs,'mn':mins})

def adult_students(request):

    students = Student.objects.filter(age__gte=18)

    return render(request, 'student_list.html', {
        'students': students
    })

def filtered_students(request):

    students = Student.objects.filter(
        Q(age__gte=18) | Q(name__startswith='A')
    )

    return render(request, 'student_list.html', {
        'students': students
    })

def student_average_age(request):
    result = Student.objects.aggregate(average_age=Avg('age'))

    return HttpResponse(f"Average Student Age: {result['average_age']}")

#3
def book_list_fbv(request):

    books = Book.objects.all()

    return render(request, 'book_list.html', {
        'books': books, 'total_books': books.count()
    })

class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_books'] = Book.objects.count()
        return context

class BookCreateView(CreateView):
    model = Book
    fields = ['title', 'author', 'price']
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')


#5
@login_required
def dashboard(request):
     return render(request,'dashboard.html')