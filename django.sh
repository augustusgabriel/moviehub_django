#!/bin/bash
echo "Create migration"
python manage.py makemigrations stock
echo "=-=-=-=-=-=-==-=-=-=-=-=-=-=-=-=-=-="

echo "Migrate"
python manage.py migrate
echo "=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-="

echo "Start server"
python manage.py runserver 0.0.0.0:8000
#python -m uvicorn mgtmstock.asgi:application --host 0.0.0.0 --port $PORT