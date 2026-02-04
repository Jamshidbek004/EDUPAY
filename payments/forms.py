from django import forms
from .models import Payment
from education.models import StudentGroup

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['student_group','amount','month','is_paid']
