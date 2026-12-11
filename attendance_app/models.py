from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from accounts.models import StudentProfile
from academics.models import Classroom, Subject


class ClassPeriod(models.Model):
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def clean(self):
        if self.teacher.role != 'teacher':
            raise ValidationError("Only teachers can be assigned to a class period.")

        if self.subject.classroom_id != self.classroom_id:
            raise ValidationError("Subject must belong to the selected classroom.")

        if self.end_time <= self.start_time:
            raise ValidationError("End time must be later than start time.")

    def __str__(self):
        return self.subject.subject_name


class Attendance(models.Model):

    STATUS_CHOICES = (
        ('present', 'Present'),
        ('absent', 'Absent'),
    )

    class_period = models.ForeignKey(ClassPeriod, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('class_period', 'student')

    def __str__(self):
        return self.student.user.username