# LMS — платформа онлайн-обучения

Учебный проект на Django REST Framework: курсы, уроки, подписки и фоновые задачи.

## Стек

- Python 3.12, Django 6, Django REST Framework
- PostgreSQL (в Docker), SQLite (локально без Docker)
- Redis (брокер Celery)
- Celery и Celery Beat (фоновые и периодические задачи)
- Docker и Docker Compose

## Запуск через Docker

1. Скопируйте пример настроек и заполните значения:
   cp .env.example .env

2. Запустите все сервисы одной командой:
   docker compose up --build -d

   Поднимутся сервисы: db (PostgreSQL), redis, web (Django), celery (воркер), celery-beat (планировщик).
   Перед стартом веб-сервера автоматически применяются миграции.

3. Создайте суперпользователя:
   docker compose exec web python manage.py createsuperuser

4. Откройте http://127.0.0.1:8000/

Остановка сервисов:
docker compose down

Остановка с удалением данных:
docker compose down -v

## Запуск без Docker

1. Создайте виртуальное окружение и установите зависимости:
   python3 -m venv venv
   source venv/bin/activate
   pip install   pip install   pip insta�копи   pip install   pip install   pip insta�копи   pip install   pip install   pip insta�ого запуска без Docker оставьте DB_ENGINE пустым — будет использован SQLite.

3. Примените миграции и запустите сервер:
   python manage.py migrate
   python manage.py runserver

4. Для фоновых задач в отдельных терминалах:
   celery -A lms_project worker -l info
   celery -A lms_project beat -l info

## Переменные окружения

Все настройки читаются из файла .env (пример в .env.example):
- SECRET_KEY, DEBUG, ALLOWED_HOSTS
- STRIPE_SECRET_KEY
- DB_ENGINE, DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
- CELERY_BROKER_URL, CELERY_RESULT_BACKEND
