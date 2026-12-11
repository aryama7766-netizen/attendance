from rest_framework import serializers
from academics.models import Classroom, Subject, TeacherAssignment


class ClassroomSerializer(serializers.ModelSerializer):

    class Meta:
        model = Classroom
        fields = '__all__'


class SubjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Subject
        fields = '__all__'


class TeacherAssignmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = TeacherAssignment
        fields = '__all__'

    def validate_teacher(self, value):
        if value.role != 'teacher':
            raise serializers.ValidationError(
                "Only users with teacher role can be assigned."
            )
        return value

    def validate(self, data):
        classroom = data.get(
            'classroom',
            self.instance.classroom if self.instance else None
        )
        subject = data.get(
            'subject',
            self.instance.subject if self.instance else None
        )

        if classroom and subject and subject.classroom_id != classroom.id:
            raise serializers.ValidationError(
                "Subject must belong to the selected classroom."
            )

        return data