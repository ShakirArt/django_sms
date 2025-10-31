from django.db import models
from django.utils.text import slugify
from django.urls import reverse
# Create your models here.

class Parent(models.Model):
    f_name= models.CharField(max_length=200)
    f_num= models.IntegerField()
    f_job= models.CharField(max_length=100)
    f_email= models.EmailField(max_length=200)
    m_name= models.CharField(max_length=200)
    m_num= models.IntegerField()
    m_job= models.CharField(max_length=100)
    m_email= models.EmailField(max_length=200)
    present_address= models.TextField()
    permanent_address= models.TextField()

    def __str__(self):
        return f"{self.f_name} & {self.m_name}"

class Student(models.Model):
    s_id= models.CharField(max_length=100, primary_key=True)
    first_name= models.CharField(max_length=200)
    last_name= models.CharField(max_length=200)
    dob= models.DateField()
    sex= models.CharField(max_length=10)
    s_class= models.CharField(max_length=50)
    section= models.CharField(max_length=10)
    s_img= models.ImageField(upload_to='student/', blank=True, null=True)
    email= models.EmailField(max_length=200)
    phone= models.CharField(max_length=20)
    address= models.CharField(max_length=300)
    parent = models.ForeignKey(Parent, on_delete=models.CASCADE)
    slug= models.SlugField(max_length=300, unique=True, blank=True)



    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.first_name}-{self.last_name}-{self.s_id}")
        super(Student, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.s_id})"
    
