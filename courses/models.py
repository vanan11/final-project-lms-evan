from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    enrollment_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title