from django.contrib.auth.forms import UserCreationForm
from django import forms

from JobPortal.models import *

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','display_name', 'email','user_type', 'password1','password2']

