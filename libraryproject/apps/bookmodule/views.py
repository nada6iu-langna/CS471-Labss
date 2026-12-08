from django.db.models import F
from apps.bookmodule.models import Publisher
from django.db.models import OuterRef, Subquery
from django.db.models import Prefetch
from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from apps.bookmodule.models import Book, Student, Address
from django.shortcuts import redirect
from django.utils import timezone
from django.shortcuts import get_object_or_404
from apps.bookmodule.forms import BookForm, StudentForm, Student2Form
from apps.bookmodule.models import Student2, Address2
from apps.bookmodule.models import Product
from apps.bookmodule.forms import ProductForm
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def index(request):
    name = request.GET.get("name") or "world!"
    return render(request, "bookmodule/index.html", {"name": name})


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')
def list_books(request):
    return render(request, 'bookmodule/list_books.html')
def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')
def links(request):
    return render(request, 'bookmodule/links.html')
# Lab 5 - Task 2
def formatting(request):
    return render(request, 'bookmodule/formatting.html')
# Lab 5 - Task 3
def listing(request):
    return render(request, 'bookmodule/listing.html')
# Lab 5 - Task 4
def tables(request):
    return render(request, 'bookmodule/tables.html')
# Lab 6 - Search Form
def search(request):

    if request.method == "POST":
        string = (request.POST.get('keyword') or '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        # Filter books
        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')
# Lab 6 - Task 2
def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }

    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }

    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }

    return [book1, book2, book3]
# Lab 7 - Task 3: Simple Query
def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})
# Lab 7 - Task 4: Complex Query
def complex_query(request):
    mybooks = Book.objects.filter(
        author__isnull=False
    ).filter(
        title__icontains='and'
    ).filter(
        edition__gte=2
    ).exclude(
        price__lte=100
    )[:10]

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')
    # Lab 8 - Task 1: Q Operator
def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 2: Multiple Q Operators
def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 3
def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) &
        ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 4: Sorting Books
def lab8_task4(request):
    books = Book.objects.all().order_by('title')

    return render(request, 'bookmodule/bookList.html', {'books': books})
# Lab 8 - Task 5: Aggregation Functions
def lab8_task5(request):
    results = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )

    return render(request, 'bookmodule/lab8_task5.html', results)
def lab8_task7(request):
    cities = Address.objects.annotate(
        student_count=Count('student')
    )

    return render(
        request,
        'bookmodule/lab8_task7.html',
        {'cities': cities}
    )
# Lab 9 - Task 1
def lab9_task1(request):
    total = Book.objects.aggregate(
        total_quantity=Sum('quantity')
    )['total_quantity'] or 1

    books = Book.objects.annotate(
        availability=F('quantity') * 100.0 / total
    )

    return render(request, 'bookmodule/lab9_task1.html', {
        'books': books
    })
# Lab 9 - Task 2
def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity', default=0)
    )

    return render(request, 'bookmodule/lab9_task2.html', {
        'publishers': publishers
    })
# Lab 9 - Task 3
def lab9_task3(request):
    oldest_book = Book.objects.filter(
        publisher=OuterRef('pk')
    ).order_by('pubdate', 'id')

    publishers = Publisher.objects.annotate(
        oldest_date=Min('book__pubdate'),
        oldest_title=Subquery(
            oldest_book.values('title')[:1]
        )
    )

    return render(request, 'bookmodule/lab9_task3.html', {
        'publishers': publishers
    })
# Lab 9 - Task 4
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(request, 'bookmodule/lab9_task4.html', {
        'publishers': publishers
    })
# Lab 9 - Task 5
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count(
            'book', filter=Q(book__rating__gte=4)
        )
    ).prefetch_related(
        Prefetch(
            'book_set',
            queryset=Book.objects.filter(rating__gte=4),
            to_attr='high_rated_books'
        )
    )

    return render(request, 'bookmodule/lab9_task5.html', {
        'publishers': publishers
    })
# Lab 9 - Task 6
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        book_count=Count(
            'book',
            filter=Q(
                book__price__gt=50,
                book__quantity__lt=5,
                book__quantity__gte=1
            )
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {
        'publishers': publishers
    })
# Lab 10 - Part 1 - Task 1
def listbooks(request):
    books = Book.objects.all()

    return render(request, 'bookmodule/lab10_part1_listbooks.html', {
        'books': books
    })
# Lab 10 - Part 1 - Task 2
def addbook(request):
    if request.method == "POST":
        Book.objects.create(
            title=request.POST.get('title'),
            author=request.POST.get('author'),
            price=request.POST.get('price'),
            edition=request.POST.get('edition'),
            pubdate=timezone.now()
        )

        return redirect('books.listbooks')

    return render(request, 'bookmodule/lab10_part1_addbook.html')
# Lab 10 - Part 1 - Task 3
def editbook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.edition = request.POST.get('edition')

        book.save()

        return redirect('books.listbooks')

    return render(request, 'bookmodule/lab10_part1_editbook.html', {
        'book': book
    })
# Lab 10 - Part 1 - Task 4
def deletebook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        book.delete()
        return redirect('books.listbooks')

    return render(request, 'bookmodule/lab10_part1_deletebook.html', {
        'book': book
    })
# Lab 10 - Part 2 - List Books
def listbooks_part2(request):
    books = Book.objects.all()

    return render(request, 'bookmodule/lab10_part2_listbooks.html', {
        'books': books
    })
# Lab 10 - Part 2 - Add Book
def addbook_part2(request):
    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            book = form.save(commit=False)
            book.pubdate = timezone.now()
            book.save()

            return redirect('books.listbooks_part2')
    else:
        form = BookForm()

    return render(request, 'bookmodule/lab10_part2_addbook.html', {
        'form': form
    })
# Lab 10 - Part 2 - Edit Book
def editbook_part2(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('books.listbooks_part2')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab10_part2_editbook.html', {
        'form': form
    })
# Lab 10 - Part 2 - Delete Book
def deletebook_part2(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        book.delete()
        return redirect('books.listbooks_part2')

    return render(request, 'bookmodule/lab10_part2_deletebook.html', {
        'book': book
    })
# Lab 11 - Task 1: List Students
@login_required
def liststudents(request):
    students = Student.objects.all()
    return render(request, 'bookmodule/lab11_task1_liststudents.html', {'students': students})


# Lab 11 - Task 1: Add Student
@login_required
def addstudent(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab11_task1_liststudents')
    else:
        form = StudentForm()

    return render(request, 'bookmodule/lab11_task1_addstudent.html', {'form': form})


# Lab 11 - Task 1: Edit Student
@login_required
def editstudent(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books.lab11_task1_liststudents')
    else:
        form = StudentForm(instance=student)

    return render(request, 'bookmodule/lab11_task1_editstudent.html', {'form': form})


# Lab 11 - Task 1: Delete Student
@login_required
def deletestudent(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('books.lab11_task1_liststudents')

    return render(request, 'bookmodule/lab11_task1_deletestudent.html', {'student': student})
# Lab 11 - Task 2: List Students
@login_required
def liststudents_task2(request):
    students = Student2.objects.all()
    return render(request, 'bookmodule/lab11_task2_liststudents.html', {'students': students})


# Lab 11 - Task 2: Add Student
@login_required
def addstudent_task2(request):
    if request.method == "POST":
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab11_task2_liststudents')
    else:
        form = Student2Form()

    return render(request, 'bookmodule/lab11_task2_addstudent.html', {'form': form})


# Lab 11 - Task 2: Edit Student
@login_required
def editstudent_task2(request, id):
    student = get_object_or_404(Student2, id=id)

    if request.method == "POST":
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books.lab11_task2_liststudents')
    else:
        form = Student2Form(instance=student)

    return render(request, 'bookmodule/lab11_task2_editstudent.html', {'form': form})


# Lab 11 - Task 2: Delete Student
@login_required
def deletestudent_task2(request, id):
    student = get_object_or_404(Student2, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('books.lab11_task2_liststudents')

    return render(request, 'bookmodule/lab11_task2_deletestudent.html', {'student': student})
# Lab 11 - Task 3: List Products
@login_required
def listproducts(request):
    products = Product.objects.all()
    return render(request, 'bookmodule/lab11_task3_listproducts.html', {'products': products})


# Lab 11 - Task 3: Add Product
@login_required
def addproduct(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('books.lab11_task3_listproducts')
    else:
        form = ProductForm()

    return render(request, 'bookmodule/lab11_task3_addproduct.html', {'form': form})


# Lab 11 - Task 3: Edit Product
@login_required
def editproduct(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('books.lab11_task3_listproducts')
    else:
        form = ProductForm(instance=product)

    return render(request, 'bookmodule/lab11_task3_editproduct.html', {'form': form})


# Lab 11 - Task 3: Delete Product
@login_required
def deleteproduct(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.delete()
        return redirect('books.lab11_task3_listproducts')

    return render(request, 'bookmodule/lab11_task3_deleteproduct.html', {'product': product})