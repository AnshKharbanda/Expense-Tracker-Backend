# Expense Tracker Backend

A REST API backend for tracking user expenses built with FastAPI, PostgreSQL, and SQLAlchemy.

## Features

### User Management

* Create User
* Get All Users
* Get User By ID
* Unique Email Validation

### Category Management

* Create Category
* Get All Categories
* Get Category By ID
* Duplicate Category Validation

### Expense Management

* Create Expense
* User Validation
* Category Validation
* Automatic Timestamp Generation

### Analytics

* Get Total Expenses By User
* Get Total Expenses By Category

## Database Design

### Users

* user_id
* user_name
* user_email

### Categories

* category_id
* category_name

### Expenses

* id
* amount
* transaction_type
* description
* date_time
* user_id
* category_id

## Concepts Learned

* FastAPI Routing
* Pydantic Validation
* SQLAlchemy ORM
* PostgreSQL Integration
* Foreign Keys
* SQLAlchemy Relationships
* Dependency Injection
* Aggregation Functions
* Git & GitHub

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic

## Project Structure

expenseanalyzer/
├── database.py
├── main.py
├── models.py
├── schemas.py
└── routers/
├── user.py
├── category.py
└── expense.py

## Author

Ansh Kharbanda
