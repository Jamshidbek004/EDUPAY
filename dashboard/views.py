
from django.db.models.functions import ExtractMonth, ExtractYear
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from education.models import Group, StudentGroup, Subject
from attendance.models import Attendance
from payments.models import Payment
from django.utils import timezone
from accounts.models import User
from django.db.models import Sum
from datetime import date
from collections import defaultdict

@login_required
def admin_dashboard(request):
    today = timezone.now().date()
    now = timezone.now()

    # STATISTIKA
    total_students = User.objects.filter(role='STUDENT').count()
    total_teachers = User.objects.filter(role='TEACHER').count()
    total_groups = Group.objects.count()

    month_income = Payment.objects.filter(
        is_paid=True,
        month__year=now.year,
        month__month=now.month
    ).aggregate(total=Sum('amount'))['total'] or 0

    # BUGUN KELMAGANLAR
    absent_today = Attendance.objects.filter(
        date=today,
        status=False
    ).select_related(
        'student_group__student',
        'student_group__group__teacher',
        'student_group__group__subject'
    )

    # BU OY TO‘LAMAGANLAR (ENG MUHIM QISM)
    unpaid_payments = Payment.objects.filter(
        is_paid=False,
        month__year=now.year,
        month__month=now.month
    ).select_related(
        'student_group__student',
        'student_group__group'
    )

    unpaid_by_group = defaultdict(list)
    for p in unpaid_payments:
        unpaid_by_group[p.student_group.group].append(p)

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_groups': total_groups,
        'month_income': month_income,
        'absent_today': absent_today,
        'unpaid_by_group': dict(unpaid_by_group),
    }

    return render(request, 'dashboard/admin_dashboard.html', context)



import datetime

@login_required
def teacher_dashboard(request):
    user = request.user
    current_year = timezone.now().year

    groups = Group.objects.filter(teacher=user)
    total_students = StudentGroup.objects.filter(group__in=groups).count()

    payments = Payment.objects.filter(
        student_group__group__in=groups,
        month__year=current_year,
        is_paid=True
    )

    month_names = {
        1: 'Yanvar', 2: 'Fevral', 3: 'Mart', 4: 'Aprel',
        5: 'May', 6: 'Iyun', 7: 'Iyul', 8: 'Avgust',
        9: 'Sentabr', 10: 'Oktabr', 11: 'Noyabr', 12: 'Dekabr'
    }

    payments_by_month = []

    raw = payments.values('month__month').annotate(total=Sum('amount'))

    for item in raw:
        m = item['month__month']
        payments_by_month.append({
            'month': m,
            'month_name': month_names[m],
            'total': item['total']
        })

    context = {
        'groups': groups,
        'total_students': total_students,
        'payments': payments,
        'payments_by_month': payments_by_month,
        'current_year': current_year
    }
    return render(request, 'dashboard/teacher_dashboard.html', context)


@login_required
def teacher_payments_by_month(request):
    user = request.user
    month = int(request.GET.get('month'))
    current_year = timezone.now().year

    payments = Payment.objects.filter(
        student_group__group__teacher=user,
        month__year=current_year,
        month__month=month,
        is_paid=True
    ).select_related(
        'student_group__student',
        'student_group__group'
    )

    month_names = {
        1:'Yanvar',2:'Fevral',3:'Mart',4:'Aprel',5:'May',6:'Iyun',
        7:'Iyul',8:'Avgust',9:'Sentabr',10:'Oktabr',11:'Noyabr',12:'Dekabr'
    }

    return render(request, 'dashboard/teacher_payments_by_month.html', {
        'payments': payments,
        'month_name': month_names[month]
    })



@login_required
def student_dashboard(request):
    student = request.user
    today = date.today()

    student_groups = StudentGroup.objects.filter(student=student)
    group_payments = []

    for sg in student_groups:
        group = sg.group
        teacher = group.teacher
        payment_done = Payment.objects.filter(
            student_group=sg,
            is_paid=True,
            month__year=today.year,
            month__month=today.month
        ).exists()
        group_payments.append({
            'group': group,
            'teacher': teacher,
            'is_paid': payment_done
        })

    # Oylik davomat
    monthly_records = Attendance.objects.filter(
        student_group__student=student,
        date__year=today.year,
        date__month=today.month
    )
    monthly_present = monthly_records.filter(status='PRESENT').count()
    monthly_absent = monthly_records.filter(status='ABSENT').count()
    monthly_attendance = int((monthly_present / (monthly_present + monthly_absent) * 100)
                             if (monthly_present + monthly_absent) > 0 else 0)

    # Yillik davomat
    yearly_records = Attendance.objects.filter(student_group__student=student, date__year=today.year)
    yearly_present = yearly_records.filter(status='PRESENT').count()
    yearly_absent = yearly_records.filter(status='ABSENT').count()
    yearly_attendance = int((yearly_present / (yearly_present + yearly_absent) * 100)
                            if (yearly_present + yearly_absent) > 0 else 0)

    context = {
        'student': student,
        'group_payments': group_payments,
        'monthly_attendance': monthly_attendance,
        'monthly_present': monthly_present,
        'monthly_absent': monthly_absent,
        'yearly_attendance': yearly_attendance,
        'yearly_present': yearly_present,
        'yearly_absent': yearly_absent,
    }

    return render(request, 'dashboard/student_dashboard.html', context)

@login_required
def teacher_students_list(request):
    groups = Group.objects.filter(teacher=request.user)
    students = StudentGroup.objects.filter(group__in=groups)

    context = {
        'students': students,
    }
    return render(request, 'education/teacher_students_list.html', context)
