from rest_framework import serializers


class AttendanceReportSerializer(serializers.Serializer):
    student_name = serializers.CharField()
    total_classes = serializers.IntegerField()
    present_classes = serializers.IntegerField()
    attendance_percentage = serializers.FloatField()