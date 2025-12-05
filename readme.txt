How to Run fitness scheduler Locally

1 step: open the terminal and write python -m venv venv
venv\Scripts\activate

2 install dependencies 
pip install -r requirements.txt  
pip install --upgrade pip
pip install Pillow --only-binary=:all:

3 step 
python manage.py migrate

4 step create super user if needed
python manage.py createsuperuser

5 run the server
python manage.py runserver
 and then just copy ip

 http://127.0.0.1:8000/

thank you!