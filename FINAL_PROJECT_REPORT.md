# FINAL PROJECT REPORT

## Identitas

Nama: Gede Pradistya Evan Aryaputra

NIM: A11.2023.14886

Kelas: A11.54403

Repository:
https://github.com/vanan11/lms-capstone

# Project Description

Project ini merupakan pengembangan Simple Learning Management System (LMS) menggunakan Django dan beberapa teknologi pendukung modern seperti PostgreSQL, Redis, MongoDB, RabbitMQ, Celery, dan Flower.

Sistem mendukung REST API untuk pengelolaan course, caching, analytics, asynchronous task processing, dan monitoring service.

---

# Technology Stack

- Django 5.2
- Django REST Framework
- PostgreSQL
- Redis
- MongoDB
- RabbitMQ
- Celery
- Celery Beat
- Flower
- Docker & Docker Compose

---

# Features Implemented

## Core Features

- Dockerized Django Application
- PostgreSQL Database Integration
- REST API Development
- Course CRUD API
- Docker Compose Multi-Container Setup

---

## Redis Features

Implemented:

- Course List Cache
- Course Detail Cache
- Cache Invalidation
- API Rate Limiting (60 requests/minute)

Example:

```python
cache.set("course_list", serializer.data, timeout=60)
```

---

## MongoDB Features

### Activity Logs

Stores:

- VIEW_COURSE

### Learning Analytics

Stores:

- Course Views
- Duration Tracking

Aggregation Example:

```javascript
db.learning_analytics.aggregate([
{
$group: {
_id: "$course_title",
total_views: { $sum: 1 },
total_duration: { $sum: "$duration_seconds" }
}
}
])
```

---

## Celery Features

Implemented Tasks:

- send_enrollment_email
- generate_certificate
- update_course_statistics
- export_course_report

Background processing uses:

- RabbitMQ
- Celery Worker
- Celery Beat
- Flower Monitoring

---

# System Architecture

```mermaid
flowchart TD

A[User]

A --> B[Django API]

B --> C[PostgreSQL]
B --> D[Redis Cache]
B --> E[MongoDB]

B --> F[RabbitMQ]

F --> G[Celery Worker]

G --> D

H[Flower]
H --> G
```

---

# Setup Instructions

Clone repository:

```bash
git clone https://github.com/USERNAME/lms-capstone.git
```

Run Docker:

```bash
docker-compose up --build
```

Run migrations:

```bash
docker exec -it lms-web python manage.py migrate
```

---

# API Endpoints

## Course List

GET

```text
/api/courses/
```

## Course Detail

GET

```text
/api/courses/1/
```

---

# Monitoring

Flower:

```text
http://localhost:5555
```

RabbitMQ Dashboard:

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

# Challenges and Solutions

## Problem

Celery worker could not connect to RabbitMQ because localhost was used inside Docker containers.

## Solution

Changed:

```python
CELERY_BROKER_URL="amqp://guest:guest@rabbitmq:5672//"
```

instead of:

```python
CELERY_BROKER_URL="amqp://guest:guest@localhost:5672//"
```

---

## Problem

Redis cache failed because localhost was used inside containers.

## Solution

Changed:

```python
redis://redis:6379/1
```

instead of:

```python
redis://localhost:6379/1
```

---

# Conclusion

Project berhasil mengintegrasikan Django, PostgreSQL, Redis, MongoDB, RabbitMQ, Celery, dan Flower dalam sebuah Simple LMS berbasis REST API.

Seluruh fitur utama seperti caching, analytics, asynchronous task processing, dan monitoring berhasil diimplementasikan menggunakan Docker Compose.