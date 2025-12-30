from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Categories
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.name

# Books
class Book(models.Model):
    STATUS_CHOICES = (
        ('available', 'Available'),
        ('issued', 'Issued'),
    )
    book_id = models.CharField(max_length=20, unique=True,default='BOOK001')
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    
    def __str__(self):
        return f"{self.title} ({self.book_id})"

# Book Issue
class BookIssue(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    issue_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)
    returned = models.BooleanField(default=False)
    fine = models.DecimalField(default=0.0, decimal_places=2, max_digits=10)

    def __str__(self):
        return f"{self.book.title} issued to {self.user.username}"

# Fine Setting
class FineSetting(models.Model):
    fine_per_day = models.DecimalField(default=1.0, decimal_places=2, max_digits=5)
