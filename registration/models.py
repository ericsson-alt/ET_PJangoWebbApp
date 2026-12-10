from django.db import models
from django.core.exceptions import ValidationError


class Student(models.Model):
    student_name = models.CharField(max_length=100)
    program = models.CharField(max_length=100)
    year_level = models.IntegerField()
    email = models.EmailField()

    def clean(self):
        super().clean()
        if self.year_level is not None and not 1 <= self.year_level <= 4:
            raise ValidationError({"year_level": "Year level must be from 1 to 4."})

    def __str__(self):
        return self.student_name
