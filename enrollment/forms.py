from django import forms
from .models import Student,Parent

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'dob', 'email', 'phone']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone Number'}),
        }



class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['first_name', 'last_name', 'relationship', 'email', 'phone']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'relationship': forms.TextInput(attrs={'placeholder': 'Relationship (Father/Mother/etc.)'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone Number'}),
        }

from .models import Subject

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'code', 'units', 'teacher', 'schedule']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Subject Name'}),
            'code': forms.TextInput(attrs={'placeholder': 'Subject Code'}),
            'units': forms.NumberInput(attrs={'placeholder': 'Units'}),
            'teacher': forms.TextInput(attrs={'placeholder': 'Teacher'}),
            'schedule': forms.TextInput(attrs={'placeholder': 'Schedule'}),
        }

from .models import School

class SchoolForm(forms.ModelForm):
    class Meta:
        model = School
        fields = ['school_name', 'address', 'year_graduated', 'honors', 'principal']
        widgets = {
            'school_name': forms.TextInput(attrs={'placeholder': 'School Name'}),
            'address': forms.TextInput(attrs={'placeholder': 'School Address'}),
            'year_graduated': forms.NumberInput(attrs={'placeholder': 'Year Graduated'}),
            'honors': forms.TextInput(attrs={'placeholder': 'Honors/Awards'}),
            'principal': forms.TextInput(attrs={'placeholder': 'Principal Name'}),
        }
