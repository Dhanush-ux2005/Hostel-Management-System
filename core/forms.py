from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

USERTYPE_CHOICES = (
    ('student', 'Student'),
    ('warden', 'Warden'),
)

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        # Optional: Store usertype into `first_name`, customize as needed
        user.first_name = self.cleaned_data["usertype"]
        if commit:
            user.save()
        return user

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    usertype = forms.ChoiceField(
        choices=[('student', 'Student'), ('warden', 'Warden')],
        required=True
    )
    terms = forms.BooleanField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'usertype', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super(RegisterForm, self).__init__(*args, **kwargs)

        # Add placeholders
        self.fields['username'].widget.attrs.update({'placeholder': 'Username'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Email Address'})
        self.fields['usertype'].widget.attrs.update({'placeholder': 'Select Usertype'})
        self.fields['password1'].widget.attrs.update({'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'placeholder': 'Confirm Password'})


from django import forms
from .models import StudentProfile

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = '__all__'

from django import forms
from .models import LeaveRequest

class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = ['leave_type', 'hour_wise', 'half_day', 'from_date', 'to_date', 'leave_reason']
        widgets = {
            'from_date': forms.DateInput(attrs={'type': 'date'}),
            'to_date': forms.DateInput(attrs={'type': 'date'}),
            'leave_reason': forms.Textarea(attrs={'rows': 3}),
        }

from django import forms
from .models import StudentDetail

class StudentDetailForm(forms.ModelForm):
    class Meta:
        model = StudentDetail
        fields = '__all__'
        widgets = {
            'select_multiple': forms.SelectMultiple(attrs={'class': 'form-control', 'multiple': True}),
            'file_upload': forms.ClearableFileInput(attrs={'class': 'custom-file-input'}),
        }


from django import forms
from .models import HostelDetail

class HostelDetailForm(forms.ModelForm):
    class Meta:
        model = HostelDetail
        fields = [
            'hostel_name', 'room_number', 'room_type',
            'student_name', 'roll_number', 'contact_number',
            'wifi', 'laundry', 'ac'
        ]
        widgets = {
            'room_type': forms.Select(attrs={'class': 'form-control'}),
            'hostel_name': forms.TextInput(attrs={'class': 'form-control'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control'}),
            'student_name': forms.TextInput(attrs={'class': 'form-control'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control'}),
            'wifi': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'laundry': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'ac': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

from django import forms
from .models import Attendance

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['date', 'status']
