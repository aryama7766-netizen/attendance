from django.urls import path
from .views import (
    ClassPeriodListCreateView,
    ClassPeriodDetailView,
    AttendanceListCreateView,
    AttendanceDetailView,
    StudentAttendanceView
)

urlpatterns = [
    path('periods/', ClassPeriodListCreateView.as_view()),
    path('periods/<int:pk>/', ClassPeriodDetailView.as_view()),

    path('attendance/', AttendanceListCreateView.as_view()),
    path('attendance/<int:pk>/', AttendanceDetailView.as_view()),

    path('my-attendance/', StudentAttendanceView.as_view()),
]