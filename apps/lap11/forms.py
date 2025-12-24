from django import forms
from .models import Student, Address

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = '__all__'

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'address']

from .models import Student2

class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ['first_name', 'last_name', 'addresses']
        # Optional: Use checkboxes instead of multi-select list
        widgets = {
            'addresses': forms.CheckboxSelectMultiple()
        }

from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['name', 'bio', 'avatar']

