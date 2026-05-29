from django import forms
from studentpre.models import Student

GENDER_CHOICES = (
     ('M','Male'),
     ('F','Female'),
     ('O','Other'),
)

JOB_CITY_CHOICE = [
    ('Delhi','Delhi'),
    ('Pune','Pune'),
    ('Ranchi','Ranchi'),
    ('Mumbai','Mumbai'),
    ('Dhanbad','Dhanbad'),
    ('Banglore','Banglore'),
    ('chennai','chennai'),
    ('Hyderabad','Hyderabad')
]

job_city = forms.MultipleChoiceField(
    choices=JOB_CITY_CHOICE,
    widget=forms.CheckboxSelectMultiple,
    label="preferred job cities",
    help_text="select one or more cities where you prefer to work",
)

class profileForm(forms.ModelForm):
    gender = forms.ChoiceField(choices=GENDER_CHOICES,widget=forms.RadioSelect)
    class Meta:
        model = Student
        fields =[
            'stu_id',
            'stu_name',
            'stu_surname',
            'stu_email',
            'stu_phone',
            'stu_address',
            'stu_state',
            'stu_city',
            'stu_country',
            'pin',
            'stu_dob',
            'gender',
            'locality',
            'mobile_number',
            'profile_image',
            'my_file'
        ]
        widgets = {
            'stu_name': forms.TextInput(attrs={'class': 'form-control'}),
            'stu_dob': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'gender':forms.RadioSelect(attrs={'class':'form-check-input'}),
            'locality':forms.TextInput(attrs={'class':'form-control','placeholder':'Write your locality'}),
            'stu_surname':forms.TextInput(attrs={'class':'form-control'}),
            'stu_email':forms.EmailInput(attrs={'class':'form-control'}),
            'stu_phone':forms.TextInput(attrs={'class':'form-control'}),
            'stu_address':forms.TextInput(attrs={'class':'form-control'}),
            'stu_state':forms.Select(attrs={'class':'form-control'}),
            'stu_city':forms.TextInput(attrs={'class':'form-control'}),
            'stu_country':forms.TextInput(attrs={'class':'form-control'}),
            'pin':forms.TextInput(attrs={'class':'form-control'}),
            'mobile_number':forms.TextInput(attrs={'class':'form-control'}),
            'profile_image':forms.FileInput(attrs={'class':'form-control'}),
            'my_file':forms.FileInput(attrs={'class':'form-control'})
        }

        labels = {
            'stu_id':'Student ID',
            'stu_name':'First Name',
            'stu_surname':'Last Name',
            'stu_email':'Email',
            'stu_phone':'Phone',
            'stu_address':'Address',
            'stu_state':'State',
            'stu_city':'City',
            'stu_country':'Country',
            'pin':'Pin Code',
            'stu_dob':'Date of Birth',
            'gender':'Gender',
            'locality':'Locality',
            'mobile_number':'Mobile Number',
            'profile_image':'Profile Image',
            'my_file':'File'
        }
        help_texts = {
            'profile_image':'upload your profile image',
            'my_file':'optional:Attach any additional documents (PDF, DOCx, etc.)'
        }