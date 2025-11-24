
from django.contrib.auth import views as auth_views
from django.urls import path
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User
from django.shortcuts import render, redirect


# Custom signup form
class CustomSignupForm(UserCreationForm):
    name = forms.CharField(max_length=150, label='Full Name')
    gender = forms.ChoiceField(choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')])
    address = forms.CharField(widget=forms.Textarea, label='Address')
    campus_building = forms.CharField(max_length=100, label='Campus Building')
    campus_department = forms.CharField(max_length=100, label='Campus Department')
    tel_number = forms.CharField(max_length=20, label='Telephone Number')
    email = forms.EmailField(label='Email')
    user_title = forms.ChoiceField(choices=[('teacher', 'Teacher'), ('student', 'Student')], label='User Title')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'name', 'gender', 'address', 'campus_building', 'campus_department', 'tel_number', 'email', 'user_title', 'password1', 'password2')

def signup(request):
    if request.method == 'POST':
        form = CustomSignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.first_name = form.cleaned_data['name']
            user.save()
            # Optionally, save extra fields to a profile model here
            return redirect('shop:login')
    else:
        form = CustomSignupForm()
    return render(request, 'shop/signup.html', {'form': form})

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='shop/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('signup/', signup, name='signup'),
]
