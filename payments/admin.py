from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('student_group','month','amount','is_paid')
    list_filter = ('month','is_paid','student_group')
