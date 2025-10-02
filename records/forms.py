from django import forms
class AddStudentForm(forms.Form):
    student_id = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'placeholder':'Student ID','class':'form-control'}))
    name = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'placeholder':'Name','class':'form-control'}))
    department = forms.CharField(max_length=200, required=False, widget=forms.TextInput(attrs={'placeholder':'Department','class':'form-control'}))
    grade = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'placeholder':'Grade','class':'form-control'}))

class SearchForm(forms.Form):
    student_id = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'placeholder':'Enter Student ID','class':'form-control'}))
