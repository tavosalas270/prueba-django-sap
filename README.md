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
