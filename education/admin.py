from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Subject, Group, StudentGroup

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name','subject','teacher')
    list_filter = ('subject','teacher')

@admin.register(StudentGroup)
class StudentGroupAdmin(admin.ModelAdmin):
    list_display = ('student','group','joined_date')
    list_filter = ('group','joined_date')
