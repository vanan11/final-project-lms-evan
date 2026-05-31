import csv
from datetime import datetime
from celery import shared_task

from .models import Course


@shared_task
def send_enrollment_email(student_email, course_name):
    message = f"Email enrollment dikirim ke {student_email} untuk course {course_name}"
    print(message)
    return message


@shared_task
def generate_certificate(student_name, course_name):
    certificate = f"Certificate generated for {student_name} - {course_name}"
    print(certificate)
    return certificate


@shared_task
def update_course_statistics():
    courses = Course.objects.all()

    for course in courses:
        course.enrollment_count += 1
        course.save()

    return "Course statistics updated"


@shared_task
def export_course_report():
    filename = f"course_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID", "Title", "Description", "Enrollment Count"])

        courses = Course.objects.all()
        for course in courses:
            writer.writerow([
                course.id,
                course.title,
                course.description,
                course.enrollment_count
            ])

    return f"Report exported: {filename}"
