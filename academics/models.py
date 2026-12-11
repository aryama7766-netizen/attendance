
from django.db import models
from accounts.models import CustomUser


class Classroom(models.Model):

    class_name = models.CharField(max_length=50)
    section = models.CharField(max_length=10)
    academic_year = models.CharField(max_length=20)

    def __str__(self):
        return self.class_name


class Subject(models.Model):

    subject_name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=20, unique=True)
    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE,
        related_name='subjects'
    )

    def __str__(self):
        return self.subject_name


class TeacherAssignment(models.Model):

    teacher = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'teacher'}
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.teacher.role != 'teacher':
            raise ValidationError("Only teachers can be assigned.")

        if self.subject.classroom_id != self.classroom_id:
            raise ValidationError("Subject must belong to the selected classroom.")

    def __str__(self):
        return self.teacher.username
