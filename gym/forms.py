
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model
from .models import Trainer, ClassSession, Goal

User = get_user_model()

class LoginForm(AuthenticationForm):
    pass

class SignUpForm(UserCreationForm):
    ROLE_CHOICES = [('user','User'),('admin','Admin')]
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class':'form-select'}))
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username','email','password1','password2','role')

class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name','bio','active']

class SessionForm(forms.ModelForm):
    class Meta:
        model = ClassSession
        fields = ['title','trainer','schedule','capacity','description']
        widgets = {'schedule': forms.DateTimeInput(attrs={'type':'datetime-local'})}

class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['title','description','target_date','progress_pct','status']
        widgets = {'target_date': forms.DateInput(attrs={'type':'date'})}
