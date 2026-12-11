from django.urls import path

from  academics.views import *
    


urlpatterns = [

    # Classroom URLs
    path('classrooms/', ClassroomListCreateView.as_view()),
    path('classrooms/<int:pk>/', ClassroomDetailView.as_view()),

    # Subject URLs
    path('subjects/', SubjectListCreateView.as_view()),

    path('subjects/<int:pk>/', SubjectDetailView.as_view()),

    # Teacher Assignment URLs
    path('teacher-assignments/', TeacherAssignmentListCreateView.as_view()),
    path('teacher-assignments/<int:pk>/', TeacherAssignmentDetailView.as_view()),

]