from django import forms
from .models import Account

class RegistrationForm(forms.ModelForm):

    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Enter Password'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}))

    class Meta:
        model = Account
        fields = ['first_name','email', 'last_name','phone']

    def clean(self):
        cleaned_data = super(RegistrationForm,self).clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError("Passwords don't match")

        return cleaned_data

    def __init__(self , *args, **kwargs):
        super(RegistrationForm,self).__init__(*args, **kwargs)
        self.fields['first_name'].widget.attrs['placeholder'] = 'Enter the First Name'
        self.fields['last_name'].widget.attrs['placeholder'] = 'Enter the Last Name'
        self.fields['email'].widget.attrs['placeholder'] = 'Enter the Email'
        self.fields['phone'].widget.attrs['placeholder'] = 'Enter the Phone Number'
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control'

