from rest_framework import serializers
from .models import ClassPeriod, Attendance
from academics.models import TeacherAssignment


class ClassPeriodSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClassPeriod
        fields = '__all__'
        read_only_fields = ['teacher']

    def validate(self, data):
        classroom = data.get(
            'classroom',
            self.instance.classroom if self.instance else None
        )

        subject = data.get(
            'subject',
            self.instance.subject if self.instance else None
        )

        teacher = (
            self.instance.teacher
            if self.instance
            else self.context['request'].user
        )

        start_time = data.get(
            'start_time',
            self.instance.start_time if self.instance else None
        )

        end_time = data.get(
            'end_time',
            self.instance.end_time if self.instance else None
        )

        if teacher.role != 'teacher':
            raise serializers.ValidationError(
                "Only teachers can create class periods."
            )

        if classroom and subject and subject.classroom_id != classroom.id:
            raise serializers.ValidationError(
                "Subject must belong to the selected classroom."
            )

        if start_time and end_time and end_time <= start_time:
            raise serializers.ValidationError(
                "End time must be later than start time."
            )

        assigned = TeacherAssignment.objects.filter(
            teacher=teacher,
            classroom=classroom,
            subject=subject
        ).exists()

        if not assigned:
            raise serializers.ValidationError(
                "You are not assigned to this subject and classroom."
            )

        return data


class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attendance
        fields = '__all__'

    def validate(self, data):
        class_period = data.get(
            'class_period',
            self.instance.class_period if self.instance else None
        )

        student = data.get(
            'student',
            self.instance.student if self.instance else None
        )

        if class_period and student:
            if student.user.role != 'student':
                raise serializers.ValidationError(
                    "Only students can have attendance records."
                )

            if student.class_name != class_period.classroom.class_name:
                raise serializers.ValidationError(
                    "This student does not belong to the selected classroom."
                )

        return data