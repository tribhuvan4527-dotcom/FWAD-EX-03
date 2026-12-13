from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    register_no = models.CharField(max_length=20)
    department = models.CharField(max_length=50)
    course = models.CharField(max_length=50)
    email = models.EmailField()

    def __str__(self):
        return self.name
