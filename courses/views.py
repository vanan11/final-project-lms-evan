from django.core.cache import cache
from django.shortcuts import get_object_or_404
from django_ratelimit.decorators import ratelimit
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Course
from .serializers import CourseSerializer

from logs.mongo import activity_logs, learning_analytics
from datetime import datetime

@api_view(["GET", "POST"])
@ratelimit(key="ip", rate="60/m", block=True)
def course_list(request):
    if request.method == "GET":
        cached_courses = cache.get("course_list")

        if cached_courses:
            return Response({
                "source": "redis_cache",
                "data": cached_courses
            })

        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)

        cache.set("course_list", serializer.data, timeout=300)

        return Response({
            "source": "database",
            "data": serializer.data
        })

    if request.method == "POST":
        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            cache.delete("course_list")

            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


@api_view(["GET", "PUT", "DELETE"])
@ratelimit(key="ip", rate="60/m", block=True)
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    activity_logs.insert_one({
    "course_id": course.id,
    "course_title": course.title,
    "action": "VIEW_COURSE",
    "timestamp": datetime.utcnow()
})
    learning_analytics.insert_one({
    "course_id": course.id,
    "course_title": course.title,
    "event": "COURSE_VIEW",
    "duration_seconds": 30,
    "timestamp": datetime.utcnow()
})
    cache_key = f"course_detail_{course_id}"

    if request.method == "GET":
        cached_course = cache.get(cache_key)

        if cached_course:
            return Response({
                "source": "redis_cache",
                "data": cached_course
            })

        serializer = CourseSerializer(course)
        cache.set(cache_key, serializer.data, timeout=300)

        return Response({
            "source": "database",
            "data": serializer.data
        })

    if request.method == "PUT":
        serializer = CourseSerializer(course, data=request.data)

        if serializer.is_valid():
            serializer.save()
            cache.delete("course_list")
            cache.delete(cache_key)

            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    if request.method == "DELETE":
        course.delete()
        cache.delete("course_list")
        cache.delete(cache_key)

        return Response({"message": "Course deleted"})