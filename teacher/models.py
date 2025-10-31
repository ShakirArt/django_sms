from django.db import models
from django.utils.text import slugify
# Create your models here.

class Teacher(models.Model):
    SEX_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    t_id= models.CharField(max_length=100, primary_key=True)
    first_name= models.CharField(max_length=200)
    last_name= models.CharField(max_length=200)
    dob= models.DateField()
    sex = models.CharField(max_length=10, choices=SEX_CHOICES)
    sub= models.CharField(max_length=50)
    experience = models.PositiveIntegerField(help_text="Years of experience")
    t_img= models.ImageField(upload_to='teacher/', blank=True, null=True)
    email= models.EmailField(max_length=200)
    phone= models.CharField(max_length=20)
    address= models.CharField(max_length=300)
    slug= models.SlugField(max_length=300, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.first_name}-{self.last_name}-{self.t_id}")
        super(Teacher, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.t_id})"
    
