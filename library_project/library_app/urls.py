from django.urls import path
from . import views

urlpatterns = [
    # User URLs
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('', views.user_dashboard, name='user_dashboard'),
    path('books/', views.books_list, name='books_list'),
    path('books/<int:book_id>/', views.view_book, name='view_book'),
    path('request_issue/<int:book_id>/', views.request_issue, name='request_issue'),
    path('my_issues/', views.my_issues, name='my_issues'),
    path('return_request/<int:issue_id>/', views.return_request, name='return_request'),
    path('profile/', views.update_profile, name='update_profile'),

    # Admin URLs (use admin-panel prefix to avoid Django admin conflict)
    path('admin-panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/categories/', views.manage_categories, name='manage_categories'),
    path('admin-panel/categories/add/', views.add_category, name='add_category'),
    path('admin-panel/books/', views.manage_books, name='manage_books'),
    path('admin-panel/books/add/', views.add_book, name='add_book'),
    path('admin-panel/books/edit/<int:book_id>/', views.edit_book, name='edit_book'),
    path('admin-panel/books/delete/<int:book_id>/', views.delete_book, name='delete_book'),
    path('admin-panel/issues/', views.manage_issues, name='manage_issues'),
    path('admin-panel/accept_return/<int:issue_id>/', views.accept_return, name='accept_return'),
    path('admin-panel/users/', views.manage_users, name='manage_users'),
    path('admin-panel/reports/', views.reports, name='reports'),
    path('admin-panel/fine/', views.fine_settings, name='fine_settings'),
]

from django.urls import path
from . import views

