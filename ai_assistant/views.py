from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Q

from accounts.models import StudentProfile
from attendance_app.models import Attendance
from .ai_model import predict_attendance

# Create your views here.


class AttendancePredictionView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        try:
            student = StudentProfile.objects.get(
                user=request.user
            )
        except StudentProfile.DoesNotExist:
            return Response({
                "error": "Student profile not found"
            }, status=404)

        data = Attendance.objects.filter(
            student=student
        ).aggregate(
            total=Count("id"),
            present=Count("id", filter=Q(status="present"))
        )

        total = data["total"]
        present = data["present"]

        if total == 0:
            return Response({
                "message": "No attendance records available"
            })

        percentage = (present / total) * 100

        prediction = predict_attendance(percentage)

        return Response({
            "student": request.user.username,
            "total_classes": total,
            "present": present,
            "attendance_percentage": round(percentage, 2),
            "ai_prediction": prediction
        })