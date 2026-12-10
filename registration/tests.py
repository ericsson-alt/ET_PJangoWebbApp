from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Student


class StudentValidationTests(TestCase):
    def test_year_level_must_be_between_one_and_four(self):
        student = Student(
            student_name="Test Student",
            program="BSIT",
            year_level=5,
            email="test@example.com",
        )

        with self.assertRaises(ValidationError):
            student.full_clean()
