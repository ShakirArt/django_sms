from django.contrib import admin
from django.urls import path, include
from. import views

urlpatterns = [
    path('', views.index, name='index'),
    path('notices/', views.notice_list, name='notice_list'),
    path('notices/upload/', views.upload_notice, name='upload_notice'),
    path('upload-marks/', views.upload_marks, name='upload_marks'),
    path('view-marks/', views.view_marks, name='view_marks'),


]