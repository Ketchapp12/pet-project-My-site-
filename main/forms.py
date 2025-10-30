from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Subscriber, Game, Play_list, Track


class ContactForm(forms.Form):
    name = forms.CharField(label='Ваше имя', max_length=150)
    email = forms.EmailField(label='Ваш email')
    message = forms.CharField(label='Сообщение', widget=forms.Textarea)

class SubscriberForm(forms.ModelForm):
    class Meta:
        model = Subscriber
        fields = ['name', 'email','wishes']

class GameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Введите название игры',
                'class': 'form-control',
                'style': 'width: 250px;'
            }),
            'price': forms.NumberInput(attrs={
                'placeholder': 'Введите цену',
                'class': 'form-control',
                'style': 'width: 250px;'
            }),
        }

    def clean_price(self):
        price = self.cleaned_data['price']
        if price < 100:
            raise forms.ValidationError('Игра слишком дешевая!')
        return price


class Play_listForm(forms.ModelForm):
    class Meta:
        model = Play_list
        fields = '__all__'
        widgets = {
            'duration': forms.TextInput(attrs={
                'placeholder': 'например: 00:03:45',
                'class': 'form-control'
            }),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'platform': forms.TextInput(attrs={'class': 'form-control'}),
            'artist': forms.TextInput(attrs={'class': 'form-control'}),
        }

class TrackForm(forms.ModelForm):
    class Meta:
        model = Track
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'artist': forms.TextInput(attrs={'class': 'form-control'}),
            'platform': forms.TextInput(attrs={'class': 'form-control'}),
            'duration': forms.TextInput(attrs={'class': 'form-control'}),
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
