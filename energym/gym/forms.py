"""
forms.py – Energym Fitness Club Management System
Replaces raw PHP $_POST handling with typed, validated Django forms.
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import UserProfile, Address, Feedback


# ---------------------------------------------------------------------------
# Registration form  (register.php / questions.php)
# ---------------------------------------------------------------------------
class RegistrationForm(forms.Form):
    first_name = forms.CharField(
        max_length=100, label='First Name',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'})
    )
    last_name = forms.CharField(
        max_length=100, label='Last Name',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'})
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'})
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )
    confirm_password = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'})
    )
    gender = forms.ChoiceField(
        choices=UserProfile.GENDER_CHOICES,
        widget=forms.RadioSelect
    )
    phone = forms.CharField(
        max_length=15, label='Phone',
        widget=forms.TextInput(attrs={
            'class': 'form-control', 'placeholder': '10-digit phone',
            'pattern': r'\d{10}'
        })
    )
    pfitness = forms.ChoiceField(
        choices=UserProfile.FITNESS_GOAL_CHOICES,
        label='Fitness Goal',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    typefood = forms.ChoiceField(
        choices=UserProfile.FOOD_TYPE_CHOICES,
        label='Food Type',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    rate = forms.ChoiceField(
        choices=UserProfile.FITNESS_LEVEL_CHOICES,
        label='Current Fitness Level',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    height = forms.FloatField(
        label='Height (m)',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'e.g. 1.75'})
    )
    weight = forms.FloatField(
        label='Weight (kg)',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'placeholder': 'e.g. 70'})
    )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password') != cleaned.get('confirm_password'):
            raise forms.ValidationError('Passwords do not match.')
        return cleaned


# ---------------------------------------------------------------------------
# Login form  (login.php) – extends Django's built-in form for styling
# ---------------------------------------------------------------------------
class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email', 'autofocus': True})
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )


# ---------------------------------------------------------------------------
# Add Address form  (addaddress.php)
# ---------------------------------------------------------------------------
class AddressForm(forms.ModelForm):
    class Meta:
        model   = Address
        fields  = ['address']
        labels  = {'address': 'Address'}
        widgets = {
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 4})
        }


# ---------------------------------------------------------------------------
# Feedback form  (feedback.php)
# ---------------------------------------------------------------------------
class FeedbackForm(forms.ModelForm):
    class Meta:
        model   = Feedback
        fields  = ['feedback']
        labels  = {'feedback': 'Your Feedback'}
        widgets = {
            'feedback': forms.Textarea(attrs={'class': 'form-control', 'rows': 4})
        }


# ---------------------------------------------------------------------------
# BMI form  (bmi.php)
# ---------------------------------------------------------------------------
class BMIForm(forms.Form):
    mass = forms.FloatField(
        label='Weight (kg)',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'required': True})
    )
    height = forms.FloatField(
        label='Height (m)',
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'required': True})
    )
