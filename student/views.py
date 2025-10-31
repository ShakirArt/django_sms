from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student,Parent
from django.contrib import messages
# Create your views here.

def add_student(request):
    if request.method == 'POST':
        f_name = request.POST.get('f_name')
        f_num= request.POST.get('f_num')
        f_job=  request.POST.get('f_job')
        f_email=  request.POST.get('f_email')
        m_name=  request.POST.get('m_name')
        m_num= request.POST.get('m_num')
        m_job= request.POST.get('m_job')
        m_email=  request.POST.get('m_email')
        present_address= request.POST.get('present_address')
        permanent_address=  request.POST.get('permanent_address')

        s_id= request.POST.get('s_id')
        first_name= request.POST.get('first_name')
        last_name= request.POST.get('last_name')
        dob= request.POST.get('dob')
        sex=request.POST.get('sex')
        s_class= request.POST.get('s_class')
        section=request.POST.get('section')
        s_img=request.FILES.get('s_img')
        email= request.POST.get('email')
        phone=  request.POST.get('phone')

        parent= Parent.objects.create(
            f_name=f_name,
            f_num=f_num,
            f_job=f_job,
            f_email=f_email,
            m_name=m_name,
            m_num=m_num,
            m_job=m_job,
            m_email=m_email,
            present_address=present_address,
            permanent_address=permanent_address
        )

        student = Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            dob=dob,
            s_id=s_id,
            sex=sex,
            s_class=s_class,
            section=section,
            s_img=s_img,
            email=email,
            phone=phone,
            parent=parent,
        )
        messages.success(request, f"Student {first_name} {last_name} added successfully!")
        return redirect('student_list')    
    return render(request, 'students/add-student.html')

def view_student(request, slug):
    student= get_object_or_404(Student, slug =slug)
    context={'student': student}
    return render(request, 'students/student-details.html', context)

def edit_student(request, slug):
    student= get_object_or_404(Student, slug =slug)
    parent= student.parent if hasattr(student, 'parent') else None
    
    if request.method == 'POST':
        s_id= request.POST.get('s_id')
        first_name= request.POST.get('first_name')
        last_name= request.POST.get('last_name')
        dob= request.POST.get('dob')
        sex=request.POST.get('sex')
        s_class= request.POST.get('s_class')
        section=request.POST.get('section')
        s_img=request.FILES.get('s_img')
        email= request.POST.get('email')
        phone=  request.POST.get('phone')

        parent.f_name = request.POST.get('f_name')
        parent.f_num= request.POST.get('f_num')
        parent.f_job=  request.POST.get('f_job')
        parent.f_email=  request.POST.get('f_email')
        parent.m_name=  request.POST.get('m_name')
        parent.m_num= request.POST.get('m_num')
        parent.m_job= request.POST.get('m_job')
        parent.m_email=  request.POST.get('m_email')
        parent.present_address= request.POST.get('present_address')
        parent.permanent_address=  request.POST.get('permanent_address')
        parent.save()

        student.first_name=first_name
        student.last_name=last_name
        student.dob=dob
        student.s_id=s_id
        student.sex=sex
        student.s_class=s_class
        student.section=section
        student.s_img=s_img
        student.email=email
        student.phone=phone
        student.save()

        return redirect('student_list') 
    return render(request, 'students/edit-student.html', {'student': student, 'parent': parent})  

def student_list(request):
    student_list = Student.objects.select_related('parent').all()
    context = {'student_list': student_list}
    return render(request, 'students/students.html', context)

def delete_student(request, slug):
    if request.method == 'POST':
        student= get_object_or_404(Student, slug =slug)
        s_name= f"{student.first_name} {student.last_name}"
        student.delete()
        return redirect('student_list') 
    return HttpResponseForbidden()