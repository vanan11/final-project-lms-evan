# Simple LMS Extended Backend

Final Project Mata Kuliah Pemrograman Sisi Server (A11.54403)

## Project Description

Project ini merupakan pengembangan Simple Learning Management System (LMS) sebagai tugas akhir mata kuliah Pemrograman Sisi Server.

Sistem dikembangkan menggunakan Django dengan integrasi PostgreSQL, Redis, MongoDB, RabbitMQ, Celery, dan Flower untuk mendukung caching, analytics, asynchronous processing, dan monitoring backend.

---

## Technology Stack

- Django 5.2
- Django REST Framework
- PostgreSQL
- Redis
- MongoDB
- RabbitMQ
- Celery
- Celery Beat
- Flower
- Docker Compose

---

## Implemented Features

### Core Features

- Docker Compose Multi-Container
- PostgreSQL Integration
- Course REST API
- Migration Support

### Performance & API Quality

- Redis Caching for Course List and Detail
- Cache Invalidation Strategy
- API Rate Limiting (60 requests/minute)

### Analytics & Activity Tracking

- Activity Logging to MongoDB
- Learning Analytics Collection
- MongoDB Aggregation Report

### Async Processing & Notification

- Generate Certificate Async
- Export Report Async
- Scheduled Task using Celery Beat
- Flower Monitoring

---

## Run Project

Build Docker:

```bash
docker-compose up --build
```

Run Migration:

```bash
docker exec -it lms-web python manage.py migrate
```

Create Superuser:

```bash
docker exec -it lms-web python manage.py createsuperuser
```

---

## API Endpoints

Course List:

```text
http://localhost:8000/api/courses/
```

Course Detail:

```text
http://localhost:8000/api/courses/1/
```

Admin Panel:

```text
http://localhost:8000/admin/
```

---

## Monitoring

Flower Dashboard:

```text
http://localhost:5555
```

RabbitMQ Management:

```text
http://localhost:15672
```

Username:

```text
guest
```

Password:

```text
guest
```

---

## Docker Services

| Service | Description |
|----------|-------------|
| web | Django Application |
| db | PostgreSQL Database |
| redis | Redis Cache |
| mongodb | MongoDB Analytics |
| rabbitmq | Message Broker |
| celery-worker | Background Worker |
| celery-beat | Scheduled Task |
| flower | Celery Monitoring |

---

## Example Response

First request:

```json
{
    "source": "database"
}
```

Second request:

```json
{
    "source": "redis_cache"
}
```

---

## Author

Gede Pradistya Evan Aryaputra

NIM: A11.2023.14886

Final Project – Pemrograman Sisi Server  
Universitas Dian Nuswantoro