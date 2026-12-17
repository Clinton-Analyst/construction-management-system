from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=[('', 'Select a role'), *CustomUser.Roles.choices],
        help_text='Choose the access this person needs.',
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email',
                  'role', 'phone_number', 'password1', 'password2']
