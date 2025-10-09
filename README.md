Create a new folder

At new folder, create a Virtual Environment:
Example command: python -m venv venv

Execute the Virtual Environment:
Windows: venv\Scripts\activate
Linux or MacOS: source venv/bin/activate

Install all dependencies:
pip install -r requirements.txt

Prepare the migrations:
python manage.py makemigrations

Execute the migrations:
python manage.py migrate

Execute the server:
python manage.py runserver

Copy the URL at Postman application and test!
Example: http://127.0.0.1:8000/api/users/login/

Register user API: http://127.0.0.1:8000/api/users/register/
Body example:
{
  "name": "Gustavo Salas",
  "username": "tavo",
  "email": "tavosalas270@gmail.com",
  "password": "12345678"
}

Login API: http://127.0.0.1:8000/api/users/login/
Body example:
{
  "username": "tavo",
  "password": "12345678"
}

When this API works correctly return the access token, copy in all endpoints at Postman!
Bearer <access token>

SAP Mock API: http://127.0.0.1:8000/api/orders/sap/providers/
This api returns all providers


Create Order API: http://127.0.0.1:8000/api/orders/
Body example:
{
  "provider_id": 1,
  "items": [
    {"product_name": "Monitor", "quantity": 1, "price": 800},
    {"product_name": "Teclado", "quantity": 2, "price": 150}
  ],
  "user": 1
}

LogOut API: http://127.0.0.1:8000/api/users/logout/
Body example:
{
    "refresh":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc2MDA1MTE2MCwiaWF0IjoxNzU5OTY0NzYwLCJqdGkiOiJlODk5MGRhMTE2MTI0ZGUwOTVhNjQ2NTNhNTg3YjRkZCIsInVzZXJfaWQiOiIxIn0.SAwoA2TIVa-XonzZwDZO0BcObPX1pB5ts7-lweWdMSo"
}