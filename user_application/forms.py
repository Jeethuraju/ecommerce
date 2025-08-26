from django import forms

from user_application.models import User

class UserregisterForm(forms.ModelForm):

    class Meta :

        model = User

        fields = ["username","first_name","last_name","email","password"]

        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }

class LoginForm(forms.Form):

    username = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

    password = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

class Forgetform(forms.Form):

    username = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

class Otpform(forms.Form):

    otp = forms.CharField(max_length=10,widget=forms.TextInput(attrs={"class":"form-control"}))

class Resetform(forms.Form):

    new_password = forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))

    confirm_password = forms.CharField(max_length=50,widget=forms.TextInput(attrs={"class":"form-control"}))



    