# LMS Capstone Project

## Technologies

- Django
- PostgreSQL
- Redis
- MongoDB
- RabbitMQ
- Celery
- Flower

## Redis Caching

- Course List Cache
- Course Detail Cache
- Cache Invalidation
- Rate Limiting 60 requests/minute

## MongoDB

### Activity Log

Stores user activities:

- VIEW_COURSE

### Learning Analytics

Stores analytics data:

- course views
- duration tracking

### Aggregation Report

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

## Celery Tasks

1. send_enrollment_email
2. generate_certificate
3. update_course_statistics
4. export_course_report

## Architecture Diagram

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

## Redis Commands

Check keys:

```bash
docker exec -it redis-lms redis-cli
KEYS *
```

Check cache value:

```bash
GET course_list
```

## Monitoring

Flower:

http://localhost:5555

RabbitMQ:

http://localhost:15672

Username: guest

Password: guest