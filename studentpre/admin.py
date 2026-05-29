from django.contrib import admin
import studentpre
from studentpre.models import Student


@admin.register(studentpre.models.Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['stu_id','stu_name','stu_surname','stu_email','stu_phone','stu_address','stu_state','stu_city','stu_country','pin','stu_dob','gender','locality','mobile_number','profile_image','my_file' ]

# Register your models here.
