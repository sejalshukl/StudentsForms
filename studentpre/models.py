from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator

def validate_pin_length(value):
    if len(str(value)) != 6:
        raise ValidationError("Pin code must be exactly 6 digits long.")

STATE_CHOICES = (
    ('Andhra Pradesh', 'Andhra Pradesh'),
    ('Arunachal Pradesh', 'Arunachal Pradesh'),
    ('Assam', 'Assam'),
    ('Bihar', 'Bihar'),
    ('Chhattisgarh', 'Chhattisgarh'),
    ('Goa', 'Goa'),
    ('Gujarat', 'Gujarat'),
    ('Haryana', 'Haryana'),
    ('Himachal Pradesh', 'Himachal Pradesh'),
    ('Jharkhand', 'Jharkhand'),
    ('Karnataka', 'Karnataka'),
    ('Kerala', 'Kerala'),
    ('Madhya Pradesh', 'Madhya Pradesh'),
    ('Maharashtra', 'Maharashtra'),
    ('Manipur', 'Manipur'),
    ('Meghalaya', 'Meghalaya'),
    ('Mizoram', 'Mizoram'),
    ('Nagaland', 'Nagaland'),
    ('Odisha', 'Odisha'),
    ('Punjab', 'Punjab'),
    ('Rajasthan', 'Rajasthan'),
    ('Sikkim', 'Sikkim'),
    ('Tamil Nadu', 'Tamil Nadu'),
    ('Telangana', 'Telangana'),
    ('Tripura', 'Tripura'),
    ('Uttar Pradesh', 'Uttar Pradesh'),
    ('Uttarakhand', 'Uttarakhand'),
    ('West Bengal', 'West Bengal')
)


class Student(models.Model):
    stu_id = models.CharField(max_length=20,unique=True)
    stu_name = models.CharField(max_length=20)
    stu_surname = models.CharField(max_length=20)
    stu_email = models.EmailField(max_length=50)
    stu_phone = models.CharField(max_length=20)
    stu_address = models.CharField(max_length = 100)
    stu_state = models.CharField(max_length=20, choices=STATE_CHOICES)
    stu_city = models.CharField(max_length=20)
    stu_country = models.CharField(max_length=20)
    # stu_zipcode = models.CharField(max_length=20)
    pin = models.PositiveIntegerField(validators=[validate_pin_length],help_text="Enter 6 digit pin code")
    stu_dob = models.DateField()
    gender = models.CharField(max_length=10)
    locality = models.CharField(max_length=20)
    mobile_number = models.CharField(max_length=20,validators=[RegexValidator(regex=r'^\d{10}$',message="enter the mobile number in a 10 digit only")])            
    profile_image = models.ImageField(upload_to='profileimg',blank=True)
    my_file = models.FileField(upload_to='doc',blank=True)

