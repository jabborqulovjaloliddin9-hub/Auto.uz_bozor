from django import forms
from .models import Vehicle, Inquiry, Category, Brand, CarModel

class MultipleFileInput(forms.FileInput):
    allow_multiple_selected = True

class VehicleForm(forms.ModelForm):
    # Field to support uploading main image in the form
    main_image = forms.ImageField(
        label="Asosiy rasm", 
        required=True,
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control-file',
            'accept': 'image/*',
            'id': 'main_image_input'
        })
    )
    
    # Field to support uploading additional images
    additional_images = forms.FileField(
        label="Qo'shimcha rasmlar (ko'pi bilan 4 ta)",
        required=False,
        widget=MultipleFileInput(attrs={
            'multiple': True,
            'class': 'form-control-file',
            'accept': 'image/*',
            'id': 'additional_images_input'
        })
    )

    class Meta:
        model = Vehicle
        fields = [
            'category', 'brand', 'model', 'year', 'price', 'currency', 
            'mileage', 'transmission', 'fuel_type', 'engine_volume', 
            'color', 'location', 'description', 'owner_name', 'phone_number'
        ]
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select', 'id': 'id_category'}),
            'brand': forms.Select(attrs={'class': 'form-select', 'id': 'id_brand'}),
            'model': forms.Select(attrs={'class': 'form-select', 'id': 'id_model'}),
            'year': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Masalan: 2022'}),
            'price': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Masalan: 12500'}),
            'currency': forms.Select(attrs={'class': 'form-select'}),
            'mileage': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Masalan: 15000'}),
            'transmission': forms.Select(attrs={'class': 'form-select'}),
            'fuel_type': forms.Select(attrs={'class': 'form-select'}),
            'engine_volume': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.1', 'placeholder': 'Masalan: 1.5'}),
            'color': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Masalan: Oq, Qora'}),
            'location': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 4, 'placeholder': 'Mashina holati haqida batafsil ma\'lumot...'}),
            'owner_name': forms.TextInput(attrs={'class': 'form-input', 'value': 'Azimov Izzatillo'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Masalan: +998 91 790 29 27'}),
        }

class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['name', 'phone_number', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Ismingizni kiriting',
                'required': True
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Telefon raqamingiz (+998 ...)',
                'required': True
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 
                'placeholder': 'Xabar yoki savollaringizni yozing...',
                'rows': 3
            }),
        }

from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "Foydalanuvchi nomi (Username)"
        self.fields['username'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Masalan: izzatillo'
        })
        if 'password1' in self.fields:
            self.fields['password1'].label = "Parol"
            self.fields['password1'].widget.attrs.update({
                'class': 'form-input',
                'placeholder': 'Kamida 8 ta belgi'
            })
        if 'password2' in self.fields:
            self.fields['password2'].label = "Parolni takrorlang"
            self.fields['password2'].widget.attrs.update({
                'class': 'form-input',
                'placeholder': 'Parolni qayta kiriting'
            })

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "Foydalanuvchi nomi (Username)"
        self.fields['username'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Usernameni kiriting'
        })
        self.fields['password'].label = "Parol"
        self.fields['password'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Parolingizni kiriting'
        })
