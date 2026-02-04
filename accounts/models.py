from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Administrator'),
        ('TEACHER', 'O‘qituvchi'),
        ('STUDENT', 'O‘quvchi'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    # get_full_name metod AbstractUser-da mavjud, shu orqali first_name + last_name olinadi
    # first_name va last_name foydalanuvchi ismi va familiyasi uchun

    def __str__(self):
        return f"{self.get_full_name()} ({self.username})"

    # Bu qatorlar to‘qnashuvni oldini oladi
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_set',  # default user_set o‘rniga yangi nom
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions_set',  # default o‘rniga
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )

    def is_admin(self):
        return self.role == 'ADMIN'

    def is_teacher(self):
        return self.role == 'TEACHER'

    def is_student(self):
        return self.role == 'STUDENT'
