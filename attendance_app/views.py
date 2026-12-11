from rest_framework.generics import (
    ListAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.authentication import TokenAuthentication
from rest_framework.exceptions import ValidationError

from accounts.views import IsTeacher, IsStudent
from .models import ClassPeriod, Attendance
from .serializers import ClassPeriodSerializer, AttendanceSerializer


class ClassPeriodListCreateView(ListCreateAPIView):
    serializer_class = ClassPeriodSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsTeacher]

    def get_queryset(self):
        return ClassPeriod.objects.filter(
            teacher=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)


class ClassPeriodDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = ClassPeriodSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsTeacher]

    def get_queryset(self):
        return ClassPeriod.objects.filter(
            teacher=self.request.user
        )


class AttendanceListCreateView(ListCreateAPIView):
    serializer_class = AttendanceSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsTeacher]

    def get_queryset(self):
        return Attendance.objects.filter(
            class_period__teacher=self.request.user
        )

    def perform_create(self, serializer):
        class_period = serializer.validated_data['class_period']

        if class_period.teacher != self.request.user:
            raise ValidationError(
                "You can only mark attendance for your own classes."
            )

        serializer.save()


class AttendanceDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = AttendanceSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsTeacher]

    def get_queryset(self):
        return Attendance.objects.filter(
            class_period__teacher=self.request.user
        )


class StudentAttendanceView(ListAPIView):
    serializer_class = AttendanceSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsStudent]

    def get_queryset(self):
        return Attendance.objects.filter(
            student__user=self.request.user
        )