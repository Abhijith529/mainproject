from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from shop.models import Category,Product


class Signupform(UserCreationForm):
    class Meta:
        model=User
        fields=['username','password1','password2','email','first_name','last_name']

class Loginform(forms.Form):
    username=forms.CharField()
    password=forms.CharField()


class Categoryform(forms.ModelForm):
    class Meta:
        model=Category
        fields="__all__"
class Productform(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name','description','price','image','stock','category']

class Stockform(forms.ModelForm):
    class Meta:
        model=Product
        fields=['stock']