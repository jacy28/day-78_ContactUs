from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']
        error_messages = {
            'name': {
                'required': 'Please enter your name',
            },
            'email': {
                'required': 'We need your email',
                'invalid': 'Enter a valid email address',
            }
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if any(char.isdigit() for char in name):
            raise forms.ValidationError('Name should not contain numbers.')
        return name

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if Contact.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('This email already exists.')
        return email
