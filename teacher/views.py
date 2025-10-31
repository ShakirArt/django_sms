from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from .models import Teacher
from django.utils.text import slugify
from django.contrib import messages
# Create your views here.

def add_teacher(request):
    if request.method == 'POST':
        t_id= request.POST.get('t_id')
        first_name= request.POST.get('first_name')
        last_name= request.POST.get('last_name')
        dob= request.POST.get('dob')
        sex=request.POST.get('sex')
        sub= request.POST.get('sub')
        experience=request.POST.get('experience')
        t_img=request.FILES.get('t_img')
        email= request.POST.get('email')
        phone=  request.POST.get('phone')
        address= request.POST.get('address')
        

        teacher = Teacher.objects.create(
            first_name=first_name,
            last_name=last_name,
            dob=dob,
            t_id=t_id,
            sex=sex,
            sub=sub,
            experience=experience,
            t_img=t_img,
            email=email,
            phone=phone,
            address=address,
        )
        messages.success(request, f"Teacher {first_name} {last_name} added successfully!")
        return redirect('teacher_list')    
    return render(request, 'teachers/add-teacher.html')

def view_teacher(request, slug):
    teacher= get_object_or_404(Teacher, slug = slug)
    context={'teacher': teacher}
    return render(request, 'teachers/teacher-details.html', context)

def edit_teacher(request, slug):
    teacher= get_object_or_404(Teacher, slug =slug)
    
    if request.method == 'POST':
        t_id= request.POST.get('t_id')
        first_name= request.POST.get('first_name')
        last_name= request.POST.get('last_name')
        dob= request.POST.get('dob')
        sex=request.POST.get('sex')
        sub= request.POST.get('sub')
        experience=request.POST.get('experience')
        t_img=request.FILES.get('t_img')
        email= request.POST.get('email')
        phone=  request.POST.get('phone')
        address= request.POST.get('address')

        teacher.first_name=first_name
        teacher.last_name=last_name
        teacher.dob=dob
        teacher.t_id=t_id
        teacher.sex=sex
        teacher.sub=sub
        teacher.experience=experience
        teacher.t_img=t_img
        teacher.email=email
        teacher.phone=phone
        teacher.address=address

        if t_img:
            teacher.t_img = t_img

        teacher.slug = slugify(f"{first_name}-{last_name}-{t_id}")
        teacher.save()

        return redirect('teacher_list') 
    return render(request, 'teachers/edit-teacher.html', {'teacher': teacher})  

def teacher_list(request):
    teacher_list = Teacher.objects.all()
    context = {'teacher_list': teacher_list}
    return render(request, 'teachers/teachers.html', context)

def delete_teacher(request, slug):
    if request.method == 'POST':
        teacher= get_object_or_404(Teacher, slug =slug)
        t_name= f"{teacher.first_name} {teacher.last_name}"
        teacher.delete()
        return redirect('teacher_list') 
    return HttpResponseForbidden()