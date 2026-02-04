from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Salary, TeacherSalaryConfig

@admin.register(Salary)
class SalaryAdmin(admin.ModelAdmin):
    list_display = ('teacher','month','amount','is_paid')
    list_filter = ('month','is_paid','teacher')

@admin.register(TeacherSalaryConfig)
class TeacherSalaryConfigAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'percent')
