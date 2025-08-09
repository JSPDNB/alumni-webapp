from django import forms
from .models import Alumni

class AlumniRegistrationForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput())
    agreed_terms = forms.BooleanField(required=True)

    class Meta:
        model = Alumni
        fields = [
            'first_name', 'middle_name', 'last_name', 'address', 'birthdate',
            'contact_number', 'sex', 'civil_status', 'program', 'batch_year',
            'job_status', 'industry', 'email', 'username', 'password'
        ]
        widgets = {
            'birthdate': forms.DateInput(attrs={'type': 'date'}),
            'password': forms.PasswordInput(),
        }
