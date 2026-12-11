from django.contrib import admin
from .models import Classroom, Subject, TeacherAssignment

admin.site.register(Classroom)
admin.site.register(Subject)
admin.site.register(TeacherAssignment)
