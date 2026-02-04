from django import forms
from .models import Attendance
from education.models import StudentGroup

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student_group','date','status']
