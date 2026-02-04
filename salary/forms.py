from django import forms
from .models import Salary
from accounts.models import User

class SalaryForm(forms.ModelForm):
    class Meta:
        model = Salary
        fields = ['teacher','month','amount','is_paid']
        widgets = {
            'teacher': forms.Select(attrs={'queryset': User.objects.filter(role='TEACHER')})
        }
