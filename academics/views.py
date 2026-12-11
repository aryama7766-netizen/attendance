
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.authentication import TokenAuthentication

from .models import Classroom, Subject, TeacherAssignment
from .serializers import (
    ClassroomSerializer,
    SubjectSerializer,
    TeacherAssignmentSerializer
)

from accounts.views import IsAdmin


class ClassroomListCreateView(ListCreateAPIView):
    queryset = Classroom.objects.all()
    serializer_class = ClassroomSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]


class ClassroomDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Classroom.objects.all()
    serializer_class = ClassroomSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]


class SubjectListCreateView(ListCreateAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]


class SubjectDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]


class TeacherAssignmentListCreateView(ListCreateAPIView):
    queryset = TeacherAssignment.objects.all()
    serializer_class = TeacherAssignmentSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]


class TeacherAssignmentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = TeacherAssignment.objects.all()
    serializer_class = TeacherAssignmentSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]
