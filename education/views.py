
from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import User
from payments.models import Payment
from salary.models import Salary
from .models import Subject, Group, StudentGroup
from .forms import SubjectForm, GroupForm, StudentGroupForm
from django.contrib.auth.decorators import login_required
from django.db.models import Sum


@login_required
def student_groups(request):
    student = request.user

    student_groups = StudentGroup.objects.filter(
        student=student
    ).select_related(
        'group',
        'group__teacher',
        'group__subject'
    )

    return render(request, 'education/student_groups.html', {
        'groups': student_groups
    })


@login_required
def teacher_groups(request):
    groups = Group.objects.filter(teacher=request.user)
    context = {
        'groups': groups
    }
    return render(request, 'education/teacher_groups.html', context)

@login_required
def teacher_group_students(request, group_id):
    group = get_object_or_404(Group, id=group_id, teacher=request.user)
    students = StudentGroup.objects.filter(group=group).select_related('student')
    return render(request, 'dashboard/teacher_group_students.html', {
        'group': group,
        'students': students
    })

@login_required
def admin_groups_view(request):
    """
    Admin uchun barcha guruhlarni chiqaradi.
    Har bir guruhdagi talabalarni ham olish uchun
    studentgroup_set.all() orqali qo'shildi.
    """
    groups = Group.objects.all().select_related('teacher', 'subject').prefetch_related('studentgroup_set__student')

    context = {
        'groups': groups
    }
    return render(request, 'dashboard/admin_groups.html', context)

@login_required
def admin_students_view(request):
    # Barcha talabalar, role='STUDENT'
    students = User.objects.filter(role='STUDENT').order_by('last_name', 'first_name')

    context = {
        'students': students
    }
    return render(request, 'education/admin_students.html', context)


@login_required
def admin_teachers_view(request):
    teachers = User.objects.filter(role='TEACHER').order_by('last_name', 'first_name')

    # har bir o‘qituvchiga oyliklarini bog‘lab beramiz
    teacher_data = []
    for teacher in teachers:
        salaries = Salary.objects.filter(teacher=teacher)
        total_paid = salaries.filter(is_paid=True).aggregate(
            total=Sum('amount')
        )['total'] or 0

        teacher_data.append({
            'teacher': teacher,
            'salaries': salaries,
            'total_paid': total_paid
        })

    context = {
        'teacher_data': teacher_data
    }
    return render(request, 'education/admin_teachers.html', context)