from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from education.models import Group,StudentGroup
from .models import Attendance
from django.http import JsonResponse
from datetime import date


def attendance_view(request):
    today = date.today()
    groups = Group.objects.filter(teacher=request.user)

    # Har bir guruh uchun o‘quvchi + today davomatini qo‘shamiz
    group_data = []
    for g in groups:
        students = g.studentgroup_set.all()  # bu guruhdagi o‘quvchilar
        students_data = []
        for sg in students:
            attendance = sg.attendance_set.filter(date=today).first()
            students_data.append({
                'student_group': sg,
                'attendance': attendance.status if attendance else 'PRESENT'
            })
        group_data.append({
            'group': g,
            'students': students_data
        })

    context = {
        'group_data': group_data,
        'today': today
    }
    return render(request, 'attendance.html', context)


@login_required
def toggle_attendance(request):
    if request.method == 'POST':
        student_group_id = request.POST.get('student_group_id')
        today = date.today()

        from education.models import StudentGroup
        sg = StudentGroup.objects.get(id=student_group_id)

        attendance, created = Attendance.objects.get_or_create(
            student_group=sg,
            date=today,
            defaults={'status':'PRESENT'}
        )

        if not created:
            attendance.status = 'ABSENT' if attendance.status == 'PRESENT' else 'PRESENT'
            attendance.save()

        return JsonResponse({'status': attendance.status})
    return JsonResponse({'error': 'Invalid request'})

@login_required
def student_attendance(request):
    student = request.user

    # O'quvchiga tegishli student_group lar
    student_groups = StudentGroup.objects.select_related('group', 'group__teacher', 'group__subject')\
                                         .filter(student=student)

    data = []
    for sg in student_groups:
        # Kelmagan kunlar
        absent_days = Attendance.objects.filter(
            student_group=sg,
            status='ABSENT'
        ).order_by('-date')

        data.append({
            'group': sg.group,
            'absent_days': absent_days
        })

    return render(request, 'student_attendance.html', {'data': data})
