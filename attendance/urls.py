from django.urls import path
from . import views

urlpatterns = [
    path('', views.attendance_view, name='attendance'),  # Davomat sahifasi
    path('toggle/', views.toggle_attendance, name='toggle_attendance'),  # AJAX uchun toggle
    path('dashboard/student/attendance/', views.student_attendance, name='student_attendance'),

]
