from django.test import TestCase

from .models import Department, Student


class StudentPagesTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Science")

    def test_student_list_and_add_form_render(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        response = self.client.get("/add/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Save student")

    def test_student_can_be_created_and_viewed(self):
        response = self.client.post(
            "/add/",
            {
                "name": "Avery Student",
                "email": "avery@example.com",
                "age": 20,
                "department": self.department.pk,
            },
        )

        student = Student.objects.get(email="avery@example.com")
        self.assertRedirects(response, f"/{student.pk}/")
        detail_response = self.client.get(f"/{student.pk}/")
        self.assertContains(detail_response, "Avery Student")
        self.assertContains(detail_response, "Science")

    def test_student_under_18_is_rejected(self):
        response = self.client.post(
            "/add/",
            {
                "name": "Young Student",
                "email": "young@example.com",
                "age": 17,
                "department": self.department.pk,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Student age must be at least 18")
        self.assertFalse(Student.objects.filter(email="young@example.com").exists())
