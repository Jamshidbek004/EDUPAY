from django.urls import path
from . import views

urlpatterns = [
    path('student/', views.student_payments, name='student_payments'),
    path('admin/payments/', views.admin_payments, name='admin_payments'),
]
