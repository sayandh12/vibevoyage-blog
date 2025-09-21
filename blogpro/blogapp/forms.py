from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import *

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        exclude = ['user']

class BlogListForm(forms.ModelForm):
    class Meta:
        model = BlogList
        fields = '__all__'

class BlogDetailsForm(forms.ModelForm):
    class Meta:
        model = BlogDetails
        fields = '__all__'

class DetailPageForm(forms.ModelForm):
    class Meta:
        model = DetailPage
        fields = '__all__'