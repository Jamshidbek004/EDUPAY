from django.urls import path
from . import views

urlpatterns = [
    path('admins/', views.admin_groups_view, name='admin_groups'),
    path('admin/students/', views.admin_students_view, name='admin_students'),
    path('admin/teachers/', views.admin_teachers_view, name='admin_teachers'),
    path('student-groups/', views.student_groups, name='student_groups'),
    path('teacher-groups/', views.teacher_groups, name='teacher_groups'),
    path('teacher/group/<int:group_id>/students/', views.teacher_group_students, name='teacher_group_students'),
]
