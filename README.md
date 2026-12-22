# Django + PostgreSQL + worker

Example app for [Vessl](https://vessl.sh). Deploy it with the default settings and attach a PostgreSQL
database. Set `SECRET_KEY` to a long random value and `ALLOWED_HOSTS` to your app's domain, then add a
daemon with the command `python manage.py work`.

Locally: `pip install -r requirements.txt && SECRET_KEY=dev DEBUG=True python manage.py runserver`
