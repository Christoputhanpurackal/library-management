# Library Management System

A Django-based web application for managing a library's books, users, and transactions. This system allows administrators to manage books and categories, while users can browse, request, and return books.

## Features

### Admin Features
- **Dashboard**: Overview of total books, issued books, overdue books, and users with monthly issue statistics.
- **Category Management**: Add, edit, and delete book categories.
- **Book Management**: Add, edit, and delete books with details like title, author, category, and quantity.
- **Issue Management**: View and accept book returns, calculate fines for overdue books.
- **User Management**: View registered users.
- **Fine Settings**: Configure daily fine rates for overdue books.
- **Reports**: Generate reports on total books, issued books, overdue books, and total fines collected.

### User Features
- **Registration and Login**: User authentication system.
- **Dashboard**: View available books count and personal issued books.
- **Book Browsing**: Search and view available books.
- **Book Requests**: Request to issue books (14-day default period).
- **My Issues**: View personal book issues, request returns, and see fines.
- **Profile Management**: Update email and password.

## Technologies Used
- **Backend**: Django 5.0.6
- **Database**: SQLite (default Django database)
- **Frontend**: HTML, CSS (using Django templates)
- **Authentication**: Django's built-in authentication system

## Installation

1. **Clone the repository** (if applicable) or ensure you have the project files.

2. **Install Python**: Make sure Python 3.8+ is installed.

3. **Install Django**: