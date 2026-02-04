from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Payment
from .forms import PaymentForm
from django.contrib.auth.decorators import login_required
from education.models import StudentGroup, Group



@login_required
def student_payments(request):
    # Studentning o‘zi
    student = request.user

    # Faqat shu student o‘qiyotgan guruhlar
    student_groups = StudentGroup.objects.select_related(
        'group'
    ).filter(student=student)

    # Faqat shu studentning to‘lovlari
    payments = Payment.objects.select_related(
        'student_group',
        'student_group__group'
    ).filter(student_group__student=student)

    return render(request, 'payments/student_payment.html', {
        'student_groups': student_groups,
        'payments': payments
    })


@login_required
def admin_payments(request):
    groups = Group.objects.all().order_by('name')

    group_id = request.GET.get('group')
    month = request.GET.get('month')

    payments = Payment.objects.select_related(
        'student_group__student',
        'student_group__group__teacher',
        'student_group__group__subject'
    ).order_by('-month')

    if group_id and group_id != 'all':
        payments = payments.filter(student_group__group_id=group_id)

    if month and month != 'all':
        payments = payments.filter(month__month=int(month))

    context = {
        'groups': groups,
        'payments': payments,
        'selected_group': group_id or 'all',
        'selected_month': month or 'all',
    }
    return render(request, 'payments/admin_payments.html', context)