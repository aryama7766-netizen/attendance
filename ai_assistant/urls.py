from django.urls import path
from .views import AttendancePredictionView

urlpatterns = [
    path('attendance-prediction/', AttendancePredictionView.as_view(), name='attendance-prediction'),
]