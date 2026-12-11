from rest_framework.generics import CreateAPIView, RetrieveUpdateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, BasePermission, AllowAny
from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404

from accounts.models import StudentProfile, TeacherProfile
from accounts.serializers import (
    CustomUserSerializer,
    StudentProfileSerializer,
    TeacherProfileSerializer
)


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'


class IsTeacher(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'teacher'


class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'student'


class RegisterView(CreateAPIView):
    serializer_class = CustomUserSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)

            return Response({
                'message': 'User registered successfully',
                'token': token.key,
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user:
            token, created = Token.objects.get_or_create(user=user)

            return Response({
                'message': 'Login successful',
                'token': token.key,
                'user_id': user.id,
                'username': user.username,
                'role': user.role
            })

        return Response({
            'message': 'Invalid username or password'
        }, status=status.HTTP_401_UNAUTHORIZED)


class ProfileView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = CustomUserSerializer(request.user)
        return Response(serializer.data)


class StudentProfileView(CreateAPIView):
    serializer_class = StudentProfileSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsStudent]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TeacherProfileView(CreateAPIView):
    serializer_class = TeacherProfileSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsTeacher]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class StudentProfileUpdateView(RetrieveUpdateAPIView):
    serializer_class = StudentProfileSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsStudent]

    def get_object(self):
        return get_object_or_404(
            StudentProfile,
            user=self.request.user
        )


class TeacherProfileUpdateView(RetrieveUpdateAPIView):
    serializer_class = TeacherProfileSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsTeacher]

    def get_object(self):
        return get_object_or_404(
            TeacherProfile,
            user=self.request.user
        )