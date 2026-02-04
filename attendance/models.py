from django.db import models
from education.models import StudentGroup
# Create your models here.


class Attendance(models.Model):
    student_group = models.ForeignKey(StudentGroup, on_delete=models.CASCADE)
    date = models.DateField()
    status_choices = (
        ('PRESENT', 'Keldi'),
        ('ABSENT', 'Kelmadi'),
    )
    status = models.CharField(max_length=10, choices=status_choices)

    class Meta:
        unique_together = ('student_group', 'date')

    def __str__(self):
        return f"{self.student_group} - {self.date} - {self.status}"
