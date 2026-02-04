from django import forms
from .models import Subject, Group, StudentGroup
from accounts.models import User

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name']

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name','subject','teacher']
        widgets = {
            'teacher': forms.Select(attrs={'queryset': User.objects.filter(role='TEACHER')})
        }

class StudentGroupForm(forms.ModelForm):
    class Meta:
        model = StudentGroup
        fields = ['student','group']
        widgets = {
            'student': forms.Select(attrs={'queryset': User.objects.filter(role='STUDENT')})
        }
