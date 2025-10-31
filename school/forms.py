from django import forms
from .models import Notice, Marks

class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = ['title', 'description', 'file']


class MarksForm(forms.ModelForm):
    class Meta:
        model = Marks
        fields = ['student_name', 'student_id', 'subject', 'marks']
        widgets = {
            'student_name': forms.TextInput(attrs={'class': 'form-control'}),
            'student_id': forms.TextInput(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'marks': forms.NumberInput(attrs={'class': 'form-control'}),
        }
