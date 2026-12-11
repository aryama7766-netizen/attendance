from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.exceptions import ValidationError
from accounts.views import IsAdmin
from accounts.models import StudentProfile
from attendance_app.models import Attendance
from django.db.models import Count, Q, F, FloatField, ExpressionWrapper
from django.db.models.functions import Coalesce
from django.utils.dateparse import parse_date


class AttendanceReportView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]

    def get(self, request):

        reports = StudentProfile.objects.annotate(
            total_classes=Count('attendance'),
            present_classes=Count(
                'attendance',
                filter=Q(attendance__status='present')
            )
        ).annotate(
            attendance_percentage=ExpressionWrapper(
                100.0 * F('present_classes') / Coalesce(F('total_classes'), 1),
                output_field=FloatField()
            )
        )

        data = []

        for student in reports:
            data.append({
                'student_name': student.user.username,
                'total_classes': student.total_classes,
                'present_classes': student.present_classes,
                'attendance_percentage': round(
                    student.attendance_percentage or 0, 2
                )
            })

        return Response(data)


class DailyAttendanceReportView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]

    def get(self, request):

        date = request.query_params.get('date')

        if not date or not parse_date(date):
            raise ValidationError(
                "Please provide a valid date in YYYY-MM-DD format."
            )

        attendance = Attendance.objects.filter(
            class_period__date=date
        )

        data = []

        for record in attendance:
            data.append({
                'student_name': record.student.user.username,
                'subject': record.class_period.subject.subject_name,
                'date': record.class_period.date,
                'status': record.status
            })

        return Response(data)


class MonthlyAttendanceReportView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]

    def get(self, request):

        month = request.query_params.get('month')
        year = request.query_params.get('year')

        try:
            month = int(month)
            year = int(year)

            if month < 1 or month > 12 or year < 1:
                raise ValueError

        except (TypeError, ValueError):
            raise ValidationError(
                "Please provide a valid month (1-12) and year."
            )

        reports = StudentProfile.objects.annotate(
            total_classes=Count(
                'attendance',
                filter=Q(
                    attendance__class_period__date__month=month,
                    attendance__class_period__date__year=year
                )
            ),
            present_classes=Count(
                'attendance',
                filter=Q(
                    attendance__status='present',
                    attendance__class_period__date__month=month,
                    attendance__class_period__date__year=year
                )
            )
        ).annotate(
            attendance_percentage=ExpressionWrapper(
                100.0 * F('present_classes') / Coalesce(F('total_classes'), 1),
                output_field=FloatField()
            )
        ).filter(total_classes__gt=0)

        data = []

        for student in reports:
            data.append({
                'student_name': student.user.username,
                'total_classes': student.total_classes,
                'present_classes': student.present_classes,
                'attendance_percentage': round(
                    student.attendance_percentage or 0, 2
                )
            })

        return Response(data)


class NotEligibleReportView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdmin]

    def get(self, request):

        students = StudentProfile.objects.annotate(
            total_classes=Count('attendance'),
            present_classes=Count(
                'attendance',
                filter=Q(attendance__status='present')
            )
        ).annotate(
            attendance_percentage=ExpressionWrapper(
                100.0 * F('present_classes') / Coalesce(F('total_classes'), 1),
                output_field=FloatField()
            )
        ).filter(
            attendance_percentage__lt=75,
            total_classes__gt=0
        )

        data = []

        for student in students:
            data.append({
                'student_name': student.user.username,
                'total_classes': student.total_classes,
                'present_classes': student.present_classes,
                'attendance_percentage': round(
                    student.attendance_percentage or 0, 2
                ),
                'status': 'Not Eligible'
            })

        return Response(data)