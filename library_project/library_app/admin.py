from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Category, Book, BookIssue, FineSetting

admin.site.register(Category)
admin.site.register(Book)
admin.site.register(BookIssue)
admin.site.register(FineSetting)
