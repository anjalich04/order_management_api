# Order Management API

## Description
This is a Django REST Framework based Order Management API with role-based authentication using JWT. The system supports Admin and Customer roles with proper access control.

## Technologies Used
- Python
- Django
- Django REST Framework
- SimpleJWT
- SQLite

## Setup Instructions

1. Clone the repository
2. Create virtual environment:
   python -m venv venv
3. Activate virtual environment:
   source venv/bin/activate  (Mac/Linux)
4. Install dependencies:
   pip install -r requirements.txt
5. Run migrations:
   python manage.py migrate
6. Run server:
   python manage.py runserver

## Authentication
JWT Authentication is used.
Login endpoint returns access and refresh tokens.
Use access token as:

Authorization: Bearer <access_token>

## User Roles
- ADMIN: Can manage products and view all orders
- CUSTOMER: Can place orders and view only their orders

## API Endpoints

### Register
POST /api/register/

### Login
POST /api/login/

### Products
GET /api/products/
POST /api/products/
GET /api/products/<id>/
PUT /api/products/<id>/
DELETE /api/products/<id>/

### Orders
GET /api/orders/
POST /api/orders/
GET /api/orders/<id>/
PUT /api/orders/<id>/# order_management_api
