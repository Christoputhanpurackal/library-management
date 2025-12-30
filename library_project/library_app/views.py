from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import Book, Category, BookIssue, FineSetting
from datetime import timedelta, date
from django.db.models import Sum
# ------------------ USER AUTH ------------------

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Registration successful! Please login.")
        return redirect('login')
    return render(request, 'library_app/register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            else:
                return redirect('user_dashboard')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')
    return render(request, 'library_app/login.html')


@login_required
def user_logout(request):
    logout(request)
    return redirect('login')


# ------------------ ADMIN DASHBOARD ------------------
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models.functions import TruncMonth
from django.db.models import Count
from datetime import date
import json

from .models import Book, BookIssue
from django.contrib.auth.models import User


def is_admin(user):
    return user.is_staff

@login_required
@user_passes_test(is_admin, login_url='user_dashboard')
def admin_dashboard(request):

    # ---- CARDS DATA ----
    total_books = Book.objects.count()
    issued_books = BookIssue.objects.filter(returned=False).count()
    overdue_books = BookIssue.objects.filter(
        returned=False,
        due_date__lt=date.today()
    ).count()
    total_users = User.objects.count()

    # ---- MONTHLY GRAPH DATA ----
    monthly_data = (
        BookIssue.objects
        .annotate(month=TruncMonth('issue_date'))
        .values('month')
        .annotate(count=Count('id'))
        .order_by('month')
    )

    months = []
    counts = []

    for item in monthly_data:
        months.append(item['month'].strftime('%b %Y'))
        counts.append(item['count'])

    context = {
        'total_books': total_books,
        'issued_books': issued_books,
        'overdue_books': overdue_books,
        'total_users': total_users,
        'months': json.dumps(months),
        'counts': json.dumps(counts),
    }

    return render(request, 'library_app/admin_dashboard.html', context)





# ------------------ CATEGORY MANAGEMENT ------------------
@login_required
@user_passes_test(is_admin, login_url='user_dashboard')
def manage_categories(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    categories = Category.objects.all()
    return render(request, 'library_app/manage_categories.html', {'categories': categories})


@login_required
@user_passes_test(is_admin, login_url='user_dashboard')
def add_category(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST['description']
        Category.objects.create(name=name, description=description)
        messages.success(request, "Category added successfully")
        return redirect('manage_categories')
    return render(request, 'library_app/add_category.html')

@login_required
@user_passes_test(is_admin, login_url='user_dashboard')
def edit_category(request, category_id):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        category.name = request.POST['name']
        category.description = request.POST['description']
        category.save()
        messages.success(request, "Category updated successfully")
        return redirect('manage_categories')
    return render(request, 'library_app/edit_category.html', {'category': category})

@login_required
@user_passes_test(is_admin, login_url='user_dashboard')
def delete_category(request, category_id):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    messages.success(request, "Category deleted successfully")
    return redirect('manage_categories')


# ------------------ BOOK MANAGEMENT ------------------

@login_required
def manage_books(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    books = Book.objects.all()
    return render(request, 'library_app/manage_books.html', {'books': books})


@login_required
def add_book(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    categories = Category.objects.all()
    if request.method == 'POST':
        book_id = request.POST['book_id']
        title = request.POST['title']
        author = request.POST['author']
        category_id = request.POST['category']
        quantity = int(request.POST['quantity'])
        category = get_object_or_404(Category, id=category_id)
        status = 'available' if quantity > 0 else 'issued'
        Book.objects.create(book_id=book_id, title=title, author=author, category=category, quantity=quantity, status=status)
        messages.success(request, "Book added successfully")
        return redirect('manage_books')
    return render(request, 'library_app/add_book.html', {'categories': categories})


@login_required
def edit_book(request, book_id):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    book = get_object_or_404(Book, id=book_id)
    categories = Category.objects.all()
    if request.method == 'POST':
        book.book_id = request.POST['book_id']
        book.title = request.POST['title']
        book.author = request.POST['author']
        category_id = request.POST['category']
        book.category = get_object_or_404(Category, id=category_id)
        book.quantity = int(request.POST['quantity'])
        book.status = 'available' if book.quantity > 0 else 'issued'
        book.save()
        messages.success(request, "Book updated successfully")
        return redirect('manage_books')
    return render(request, 'library_app/add_book.html', {'book': book, 'categories': categories})


@login_required
def delete_book(request, book_id):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    book = get_object_or_404(Book, id=book_id)
    book.delete()
    messages.success(request, "Book deleted successfully")
    return redirect('manage_books')


# ------------------ BOOK ISSUE MANAGEMENT ------------------

@login_required
def manage_issues(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    issues = BookIssue.objects.all()
    return render(request, 'library_app/manage_issues.html', {'issues': issues})


@login_required
def accept_return(request, issue_id):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    issue = get_object_or_404(BookIssue, id=issue_id)
    if not issue.returned:
        issue.returned = True
        issue.return_date = date.today()

        # Calculate fine
        overdue_days = (issue.return_date - issue.due_date).days
        fine_setting = FineSetting.objects.first()
        if overdue_days > 0 and fine_setting:
            issue.fine = overdue_days * fine_setting.fine_per_day

        issue.book.quantity += 1
        issue.book.status = 'available'
        issue.book.save()
        issue.save()
        messages.success(request, "Book return accepted successfully")
    return redirect('manage_issues')


# ------------------ USER MANAGEMENT ------------------

@login_required
def manage_users(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    users = User.objects.filter(is_staff=False)
    return render(request, 'library_app/manage_users.html', {'users': users})


# ------------------ REPORTS ------------------

from django.db.models import Sum
from datetime import date
from .models import Book, BookIssue

def reports(request):
    total_books = Book.objects.count()
    total_issued = BookIssue.objects.count()
    overdue_books = BookIssue.objects.filter(due_date__lt=date.today(), returned=False).count()
    
    # FIXED: sum of fines
    total_fine = BookIssue.objects.aggregate(total=Sum('fine'))['total'] or 0

    context = {
        'total_books': total_books,
        'total_issued': total_issued,
        'overdue_books': overdue_books,
        'total_fine': total_fine,
    }
    return render(request, 'library_app/reports.html', context)


# ------------------ USER DASHBOARD ------------------

@login_required
def user_dashboard(request):
    books_count = Book.objects.count()
    my_issues_count = BookIssue.objects.filter(user=request.user, returned=False).count()
    return render(request, 'library_app/user_dashboard.html', {'books_count': books_count, 'my_issues_count': my_issues_count})


@login_required
def books_list(request):
    books = Book.objects.all()
    query = request.GET.get('q')
    if query:
        books = books.filter(title__icontains=query)
    return render(request, 'library_app/books_list.html', {'books': books})


@login_required
def view_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'library_app/view_book.html', {'book': book})


@login_required
def request_issue(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.quantity > 0:
        due_date = date.today() + timedelta(days=14)  # 2 weeks due
        BookIssue.objects.create(book=book, user=request.user, due_date=due_date)
        book.quantity -= 1
        if book.quantity == 0:
            book.status = 'issued'
        book.save()
        messages.success(request, f"You have successfully requested '{book.title}'")
    else:
        messages.error(request, "Book not available")
    return redirect('books_list')


@login_required
def my_issues(request):
    issues = BookIssue.objects.filter(user=request.user)
    return render(request, 'library_app/my_issues.html', {'issues': issues})


@login_required
def return_request(request, issue_id):
    issue = get_object_or_404(BookIssue, id=issue_id, user=request.user)
    if not issue.returned:
        issue.returned = True
        issue.return_date = date.today()
        overdue_days = (issue.return_date - issue.due_date).days
        fine_setting = FineSetting.objects.first()
        if overdue_days > 0 and fine_setting:
            issue.fine = overdue_days * fine_setting.fine_per_day
        issue.book.quantity += 1
        issue.book.status = 'available'
        issue.book.save()
        issue.save()
        messages.success(request, "Book return requested successfully")
    return redirect('my_issues')


@login_required
def update_profile(request):
    if request.method == 'POST':
        request.user.email = request.POST['email']
        password = request.POST['password']
        if password:
            request.user.set_password(password)
        request.user.save()
        messages.success(request, "Profile updated successfully")
        return redirect('update_profile')
    return render(request, 'library_app/update_profile.html')
from .models import FineSetting
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# ------------------ FINE MANAGEMENT ------------------

@login_required
def fine_settings(request):
    if not request.user.is_staff:
        return redirect('user_dashboard')
    
    fine = FineSetting.objects.first()  # assume only one record
    
    if request.method == 'POST':
        fine_value = request.POST.get('fine_per_day')
        if fine:
            fine.fine_per_day = fine_value
            fine.save()
            messages.success(request, f"Fine updated to {fine_value} per day")
        else:
            FineSetting.objects.create(fine_per_day=fine_value)
            messages.success(request, f"Fine set to {fine_value} per day")
        return redirect('fine_settings')
    
    return render(request, 'library_app/fine_settings.html', {'fine': fine})
