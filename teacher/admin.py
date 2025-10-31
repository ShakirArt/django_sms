from django.contrib import admin
from .models import Teacher

# Register your models here.

@admin.register(Teacher)
class teacherAdmin(admin.ModelAdmin):
    list_display= ('t_id', 'first_name','last_name', 'sub','sex', 'phone', 'email')
    search_fields= ('first_name','last_name', 's_id', 'sub', 'email')
    list_filter= ( 'sub', 'sex')
    readonly_fields= ('t_img',)