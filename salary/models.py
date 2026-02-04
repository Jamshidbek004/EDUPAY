from django.db import models
from accounts.models import User
# Create your models here.
from django.db.models import Sum

class Salary(models.Model):
    teacher = models.ForeignKey('accounts.User', limit_choices_to={'role':'TEACHER'}, on_delete=models.CASCADE)
    month = models.DateField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

    def calculate_salary(self):
        # Bu usul to‘lovlardan foiz olish uchun
        from payments.models import Payment
        payments = Payment.objects.filter(student_group__group__teacher=self.teacher, month__year=self.month.year, month__month=self.month.month, is_paid=True)
        total = payments.aggregate(Sum('amount'))['amount__sum'] or 0
        self.amount = total * 0.7  # masalan, o‘qituvchi 70% oladi
        return self.amount

    def __str__(self):
        return f"{self.teacher.username} - {self.month} - {'To‘landi' if self.is_paid else 'To‘lanmadi'}"


class TeacherSalaryConfig(models.Model):
    teacher = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'TEACHER'}
    )
    percent = models.PositiveIntegerField(
        default=30,
        help_text="Oylik foizi (masalan: 30 = 30%)"
    )

    def __str__(self):
        return f"{self.teacher.get_full_name()} - {self.percent}%"