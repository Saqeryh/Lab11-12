from django.db.models import F, ExpressionWrapper, DecimalField,Sum,Min,Avg,Max,Count
from apps.about import models
from apps.bookmodule.models import Book
from django.shortcuts import render
from apps.bookmodule.models import Publisher
from django.db.models import Q
from django.http import HttpResponse


# Create your views here.
def task1(request):
    return HttpResponse("This is Task 1!")

def bookmodule(request):
    return render(request, 'bookmodule/bookmodule.html')

def task1(request):
    total_books = 350  # Total number of books in stock (this can be dynamically fetched)
    books = Book.objects.annotate(
        percentage_availability=ExpressionWrapper(
            F('quantity') * 100 / total_books,
            output_field=DecimalField()
        )
    )
    return render(request, 'bookmodule/task1.html', {'books': books})


def task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )
    return render(request, 'bookmodule/task2.html', {'publishers': publishers})
def task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book=Min('book__pubdate')
    )
    return render(request, 'bookmodule/task3.html', {'publishers': publishers})


def task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )
    return render(request, 'bookmodule/task4.html', {'publishers': publishers})


def task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated_books=Count('book', filter=Q(book__rating__gte=4))
    )
    return render(request, 'bookmodule/task5.html', {'publishers': publishers})

def task6(request):
    publishers = Publisher.objects.annotate(
        book_count=Count('book', filter=Q(book__price__gt=50) & Q(book__quantity__gte=1) & Q(book__quantity__lte=5))
    )
    return render(request, 'bookmodule/task6.html', {'publishers': publishers})

def bookmodule(request):
    return render(request, 'bookmodule/bookmodule.html')
