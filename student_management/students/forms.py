

from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    
    class Meta:
        model = Student
        fields = '__all__'
        
    def clean_age(self):
        age = self.cleaned_data['age']
        
        if age < 18:
            raise forms.ValidationError(
                "Student age must be atleast 18"
            )
            
        return age