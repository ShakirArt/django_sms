from django.contrib import admin

# Register your models here.

from .models import Student,Parent

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display= ('f_name','m_name', 'f_num', 'm_num')
    search_fields= ('f_name','m_name', 'f_num', 'm_num')
    list_filter= ('f_name','m_name')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display= ('s_id', 'first_name','last_name', 's_class', 'section','sex', 'phone', 'email')
    search_fields= ('first_name','last_name', 's_id', 's_class', 'section', 'phone')
    list_filter= ('s_class', 'section', 'sex')
    readonly_fields= ('s_img',)