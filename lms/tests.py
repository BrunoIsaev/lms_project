from django.test import TestCase

from lms.models import Course, Lesson


class CourseModelTests(TestCase):
    def test_course_creation(self):
        course = Course.objects.create(title='Python с нуля')
        self.assertEqual(Course.objects.count(), 1)
        self.assertEqual(str(course), 'Python с нуля')

    def test_course_lessons_relation(self):
        course = Course.objects.create(title='Python с нуля')
        Lesson.objects.create(title='Урок 1', course=course)
        Lesson.objects.create(title='Урок 2', course=course)
        self.assertEqual(Lesson.objects.filter(course=course).count(), 2)


class LessonModelTests(TestCase):
    def setUp(self):
        self.course = Course.objects.create(title='Python с нуля')

    def test_lesson_creation(self):
        lesson = Lesson.objects.create(title='Урок 1', course=self.course)
        self.assertEqual(str(lesson), 'Урок 1')
        self.assertEqual(lesson.course, self.course)

    def test_lesson_cascade_delete(self):
        Lesson.objects.create(title='Урок 1', course=self.course)
        self.course.delete()
        self.assertEqual(Lesson.objects.count(), 0)
