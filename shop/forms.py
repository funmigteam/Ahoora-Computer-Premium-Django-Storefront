from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'phone', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'نام و نام خانوادگی شما'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'شماره تماس (اختیاری)'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'ایمیل (اختیاری)'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'موضوع پیام'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'placeholder': 'متن پیام خود را بنویسید...', 'rows': 5
            }),
        }
