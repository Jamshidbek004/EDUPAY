from django.db import models

# Create your models here.
from education.models import StudentGroup
class Payment(models.Model):
    student_group = models.ForeignKey(StudentGroup, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.DateField()  # oy sifatida saqlaymiz
    is_paid = models.BooleanField(default=False)

    class Meta:
        unique_together = ('student_group', 'month')

    def __str__(self):
        return f"{self.student_group} - {self.month} - {'To‘langan' if self.is_paid else 'Qarzdor'}"
