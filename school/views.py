from django.shortcuts import render, redirect
from .models import Notice, Marks
from .forms import NoticeForm, MarksForm
from student.models import Student
from teacher.models import Teacher

def index(request):
    best_student = Student.objects.all()[1]
    best_teacher = Teacher.objects.first()
    context = {
        'total_students': Student.objects.count(),
        'total_teachers': Teacher.objects.count(),
        'total_notices': Notice.objects.count(),
        'best_student': best_student,
        'best_teacher': best_teacher,
    }
    return render(request, 'home/index.html', context)

def upload_notice(request):
    if request.method == 'POST':
        form = NoticeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('notice_list')
    else:
        form = NoticeForm()
    return render(request, 'notices/upload.html', {'form': form})

def notice_list(request):
    notices = Notice.objects.order_by('-uploaded_at')
    return render(request, 'notices/list.html', {'notices': notices})


def upload_marks(request):
    if request.method == 'POST':
        form = MarksForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_marks')
    else:
        form = MarksForm()
    return render(request, 'marks/upload_marks.html', {'form': form})

def view_marks(request):
    all_marks = Marks.objects.all().order_by('-uploaded_at')
    return render(request, 'marks/view_marks.html', {'marks': all_marks})
