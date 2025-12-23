from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Pokupatel, Tovar, Zakaz, ZakazItem


class UserRegisterForm(UserCreationForm):
    """User registration form"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    phone = forms.CharField(max_length=20, required=True)
    address = forms.CharField(widget=forms.Textarea, required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']


class PokupatelForm(forms.ModelForm):
    class Meta:
        model = Pokupatel
        fields = ['first_name', 'last_name', 'email', 'phone', 'address']


class TovarForm(forms.ModelForm):
    class Meta:
        model = Tovar
        fields = ['name', 'brand', 'model', 'description', 'price', 'stock', 'image_url']


class ZakazForm(forms.ModelForm):
    class Meta:
        model = Zakaz
        fields = ['customer', 'status', 'total_amount', 'shipping_address']


class ZakazItemForm(forms.ModelForm):
    class Meta:
        model = ZakazItem
        fields = ['product', 'quantity', 'price']
