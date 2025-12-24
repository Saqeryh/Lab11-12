from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from .models import Book
from django.db.models import Avg, Max, Min, Sum, Count
from .models import Student, Address
from .forms import BookForm

# Create your views here.

def home(request):
    return render(request, 'about/home.html')  # تأكد من وجود القالب 'home.html'


def aboutt(request):
    return HttpResponse("about page")

mybook = Book(title = 'Continuous Delivery',
author = 'J.Humble and D. Farley', edition = 1)
mybook.save()


def task1(request):
    books = Book.objects.filter(Q(price__lte=80))  # استخدم Q لاستعلام الكتب التي سعرها أقل من أو يساوي 80
    return render(request, 'about/task1.html', {'books': books})
def task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'about/task2.html', {'books': books})

def task3(request):
    books = Book.objects.filter(
        Q(edition__lte=3) & ~Q(title__icontains='qu') & ~Q(author__icontains='qu')
    )
    return render(request, 'about/task3.html', {'books': books})

def task4(request):
    books = Book.objects.all().order_by('title')  # ترتيب الكتب حسب العنوان
    return render(request, 'about/task4.html', {'books': books})

def task5(request):
    # حساب البيانات الإجمالية
    total_books = Book.objects.count()  # عدد الكتب
    total_price = Book.objects.aggregate(Sum('price'))['price__sum']  # إجمالي السعر
    average_price = Book.objects.aggregate(Avg('price'))['price__avg']  # متوسط السعر
    max_price = Book.objects.aggregate(Max('price'))['price__max']  # أقصى سعر
    min_price = Book.objects.aggregate(Min('price'))['price__min']  # أقل سعر

    context = {
        'total_books': total_books,
        'total_price': total_price,
        'average_price': average_price,
        'max_price': max_price,
        'min_price': min_price,
    }

    return render(request, 'about/task5.html', context)

def task6(request):
    # مثال لإنشاء بعض البيانات في نماذج Student و Address
    if not Address.objects.exists():
        # إذا لم يكن هناك عنوان، ننشئ بعض البيانات التجريبية
        address = Address(city="New York")
        address.save()

    if not Student.objects.exists():
        # إذا لم يكن هناك طلاب، ننشئ بعض البيانات التجريبية
        student = Student(name="John Doe", age=20, address=address)
        student.save()

    # استرجاع جميع البيانات من قاعدة البيانات
    students = Student.objects.all()
    addresses = Address.objects.all()

    context = {
        'students': students,
        'addresses': addresses,
    }

    return render(request, 'about/task6.html', context)

def task7(request):
    student_count = Student.objects.values('address__city').annotate(num_students=Count('id'))
    return render(request, 'about/task7.html', {'student_count': student_count})

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')  # البحث عن الكتب التي تحتوي على 'and' في العنوان
    return render(request, 'about/bookList.html', {'books': mybooks})
class Meta:
        db_table = 'about_book'   

def lookup_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    if len(mybooks) >= 1:
        return render(request, 'about/bookList.html', {'books': mybooks})
    else:
        return render(request, 'about/index.html')
class Meta:
        db_table = 'about_book'   


def list_books(request):
    books = Book.objects.all()
    return render(request, 'about/list_books.html', {'books': books})

def add_book(request):
    if request.method == 'POST':
        title = request.POST['title']
        author = request.POST['author']
        Book.objects.create(title=title, author=author)
        return redirect('list_books')
    return render(request, 'about/add_book.html')

def edit_book(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.save()
        return redirect('list_books')
    return render(request, 'about/edit_book.html', {'book': book})

def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('list_books')

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_books')
    else:
        form = BookForm()
    return render(request, 'about/add_book.html', {'form': form})
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('list_books')
    else:
        form = BookForm(instance=book)
    return render(request, 'about/edit_book.html', {'form': form})
