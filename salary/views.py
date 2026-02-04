from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Salary
from .forms import SalaryForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Sum
from datetime import date
from payments.models import Payment
from education.models import Group
from .models import TeacherSalaryConfig
@login_required
def salary_list(request):
    salaries = Salary.objects.all()
    return render(request,'salary_list.html',{'salaries':salaries})

@login_required
def add_salary(request):
    if request.method == 'POST':
        form = SalaryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('salary_list')
    else:
        form = SalaryForm()
    return render(request,'salary/add_salary.html',{'form':form})

def teacher_salary_view(request):
    teacher = request.user

    today = date.today()
    current_month_start = date(today.year, today.month, 1)

    # 🔹 O‘qituvchi foizi
    config = TeacherSalaryConfig.objects.filter(teacher=teacher).first()
    percent = config.percent if config else 0

    # 🔹 O‘qituvchining guruhlari
    groups = Group.objects.filter(teacher=teacher)

    salary_by_group = []
    total_salary = 0

    for group in groups:
        paid_sum = Payment.objects.filter(
            student_group__group=group,
            month__year=today.year,
            month__month=today.month,
            is_paid=True
        ).aggregate(total=Sum('amount'))['total'] or 0

        group_salary = paid_sum * percent / 100
        total_salary += group_salary

        salary_by_group.append({
            'group': group,
            'paid_sum': paid_sum,
            'salary': group_salary
        })

    # 🔹 JORIY OY UCHUN Salary yozuvi (avto)
    salary_obj, created = Salary.objects.get_or_create(
        teacher=teacher,
        month=current_month_start,
        defaults={'amount': total_salary}
    )

    # agar mavjud bo‘lsa — yangilab turadi
    if not salary_obj.is_paid:
        salary_obj.amount = total_salary
        salary_obj.save()

    # 🔹 OLDINGI TO‘LANGAN OYLIKLAR
    paid_salaries = Salary.objects.filter(
        teacher=teacher,
        is_paid=True
    ).order_by('-month')

    context = {
        'salary_by_group': salary_by_group,
        'total_salary': total_salary,
        'percent': percent,
        'month_name': today.strftime('%B'),
        'paid_salaries': paid_salaries,   # 👈 HTML ga ketadi
    }

    return render(request, 'salary/teacher_salary.html', context)
