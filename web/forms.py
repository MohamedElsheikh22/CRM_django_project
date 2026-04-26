from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.forms.widgets import PasswordInput, TextInput
from .models import Record

#Register
class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

#Login
class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=TextInput())
    password = forms.CharField(widget=PasswordInput())

#CreateRecord
class CreateRecordForm(forms.ModelForm):
    class Meta:
        model = Record
        fields = ['category', 'firstname', 'lastname', 'phone', 'address', 'tall', 'weight']
    
#UpdateRecord
class UpdateRecord(forms.ModelForm):
    class Meta:
        model = Record
        fields = ['category', 'firstname', 'lastname', 'phone', 'address', 'tall', 'weight']

