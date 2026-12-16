from django.contrib.auth import get_user_model
from django.test import TestCase

from lms.models import Course, Lesson


class CourseModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email='owner@example.com', password='testpass123'
        )

    def test_course_creation(self):
        course = Course.objects.create(
            title='Python с нуля', description='Базовый курс', owner=self.user
        )
        self.assertEqual(Course.objects.count(), 1)
        self.assertEqual(str(course), 'Python с нуля')
        self.assertEqual(course.owner, self.user)

    def test_course_lessons_relation(self):
        course = Course.objects.create(title='Python с нуля', owner=self.user)
        Lesson.objects.create(title='Урок 1', course=course)
        Lesson.objects.create(title='Урок 2', course=course)
        self.assertEqual(course.lessons.count(), 2)


class LessonModelTests(TestCase):
    def setUp(self):
        self.course = Course.objects.create(title='Python с нуля')

    def test_lesson_creation(self):
        lesson = Lesson.objects.create(
            title='Урок 1', description='Введение', course=self.course
        )
        self.assertEqual(str(lesson), 'Урок 1')
        self.assertEqual(lesson.course, self.course)

    def test_lesson_cascade_delete(self):
        Lesson.objects.create(title='Урок 1', course=self.course)
        self.course.delete()
        self.assertEqual(Lesson.objects.count(), 0)
