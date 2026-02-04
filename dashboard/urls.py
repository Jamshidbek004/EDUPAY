from django.urls import path
from . import views

urlpatterns = [
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('teacher-students/', views.teacher_students_list, name='teacher_students_list'),
    path('teacher/payments/', views.teacher_payments_by_month, name='teacher_payments_by_month'),
]
