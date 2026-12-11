
from django.urls import path
from .views import AttendanceReportView, DailyAttendanceReportView, MonthlyAttendanceReportView,  NotEligibleReportView
urlpatterns = [
    path('attendance/', AttendanceReportView.as_view()),
    path('daily-attendance/', DailyAttendanceReportView.as_view()),
    path('monthly-attendance/', MonthlyAttendanceReportView.as_view()),
    path('not-eligible/', NotEligibleReportView.as_view()),
]
