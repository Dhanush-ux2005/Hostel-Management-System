from django.contrib import admin
from .models import StudentProfile  # Import your model

from django.contrib import admin
from .models import StudentProfile

class StudentProfileAdmin(admin.ModelAdmin):
    list_display = [
        'get_username',
        'get_email',
        'firstname',
        'lastname',
        'department',
        'year',
        'roll_number',
        'get_staff_status',
    ]
    search_fields = ['user__username', 'firstname', 'lastname', 'roll_number']
    list_filter = ['department', 'year']

    def get_username(self, obj):
        return obj.user.username if obj.user else '-'
    get_username.short_description = 'Username'

    def get_email(self, obj):
        return obj.user.email if obj.user else '-'
    get_email.short_description = 'Email Address'

    def get_staff_status(self, obj):
        return obj.user.is_staff if obj.user else False
    get_staff_status.boolean = True
    get_staff_status.short_description = 'Staff Status'

admin.site.register(StudentProfile, StudentProfileAdmin)

from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'status')  # Add 'status' here

from django.contrib import admin
from .models import HostelDetail

@admin.register(HostelDetail)
class HostelDetailAdmin(admin.ModelAdmin):
    list_display = ('user', 'hostel_name', 'room_number', 'room_type', 'student_name', 'roll_number', 'contact_number')
    list_filter = ('hostel_name', 'room_type', 'wifi', 'laundry', 'ac')
    search_fields = ('student_name', 'roll_number', 'user__username')
