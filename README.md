# Task Queue API

An asynchronous task processing API built with Django, Celery, and Redis.

## Tech Stack

- Python 3.12
- Django REST Framework
- Celery
- Redis (broker)
- django-celery-results (result backend)

## Features

- Queue background tasks (e.g. simulated email sending)
- Check task status and result by task ID
- Async processing so API responses stay fast

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/tasks/send-email/ | Queue an email task |
| GET | /api/tasks/status/{task_id}/ | Check task status/result |

## Installation

```bash
git clone https://github.com/monaabb/task-queue-api.git
cd task-queue-api
pip install -r requirements.txt
python manage.py migrate
```

## Running

Requires Redis running locally.

```bash
# Terminal 1
redis-server

# Terminal 2
celery -A config worker --loglevel=info

# Terminal 3
python manage.py runserver
```
