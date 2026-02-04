from django.db import models

# Create your models here.
from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Group(models.Model):
    name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey('accounts.User', limit_choices_to={'role': 'TEACHER'}, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} - {self.subject.name}"


class StudentGroup(models.Model):
    student = models.ForeignKey('accounts.User', limit_choices_to={'role':'STUDENT'}, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    joined_date = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'group')

    def __str__(self):
        return f"{self.student.username} - {self.group.name}"
