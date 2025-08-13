# models.py

from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    reg_no = models.CharField(max_length=20, unique=True)
    block = models.CharField(max_length=10)
    room = models.CharField(max_length=10)
    mobile = models.CharField(max_length=15)
    email = models.EmailField()
    photo = models.ImageField(upload_to='student_photos/', default='photo.png')

    def __str__(self):
        return self.name


from django.db import models

class StudentDetail(models.Model):
    checkbox_1 = models.BooleanField(default=False)
    checkbox_2 = models.BooleanField(default=False)
    radio_choice = models.CharField(max_length=20, blank=True)
    select_choice = models.CharField(max_length=20, blank=True)
    select_multiple = models.JSONField(default=list)  # store as a list
    switch_1 = models.BooleanField(default=False)
    switch_2 = models.BooleanField(default=False)
    range_1 = models.IntegerField(default=50)
    file_upload = models.FileField(upload_to='uploads/', blank=True)

    def __str__(self):
        return f"StudentDetail {self.id}"

from django.db import models
from django.utils import timezone

from django.contrib.auth.models import User

from django.db import models
from django.contrib.auth.models import User
class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    firstname = models.CharField(max_length=100)
    middlename = models.CharField(max_length=100, blank=True, null=True)
    lastname = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    dob = models.DateField()
    blood_group = models.CharField(max_length=10)
    marital_status = models.CharField(max_length=20)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    photo1 = models.ImageField(upload_to='photos/', blank=True, null=True)
    adhar_no = models.CharField(max_length=20)
    language = models.CharField(max_length=50)
    full_address = models.TextField()
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    nation = models.CharField(max_length=50)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    parent1_email = models.EmailField(blank=True, null=True)
    parent1_mobile = models.CharField(max_length=15, blank=True, null=True)
    parent2_email = models.EmailField(blank=True, null=True)
    parent2_mobile = models.CharField(max_length=15, blank=True, null=True)

    DEPARTMENT_CHOICES = [
        ('CSE', 'Computer Science Engineering'),
        ('ECE', 'Electronics and Communication Engineering'),
        ('EEE', 'Electrical and Electronics Engineering'),
        ('MECH', 'Mechanical Engineering'),
        ('CIVIL', 'Civil Engineering'),
    ]

    YEAR_CHOICES = [
        ('1', '1st Year'),
        ('2', '2nd Year'),
        ('3', '3rd Year'),
        ('4', '4th Year'),
    ]

    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, default="ESEC")
    year = models.CharField(max_length=1, choices=YEAR_CHOICES, default='1')
    roll_number = models.CharField(max_length=20, unique=False, default="0")
    college_name = models.CharField(max_length=100, default="ESEC")
    hostel_name = models.CharField(max_length=100, blank=True, null=True)
    room_number = models.CharField(max_length=10, blank=True, null=True)

    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        if self.user and not self.roll_number:
            self.roll_number = self.user.username
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.firstname} {self.lastname} ({self.roll_number})"

class LeaveRequest(models.Model):
    LEAVE_TYPES = [
        ('Home-Visit', 'Home-Visit'),
        ('Sick Leave', 'Sick Leave'),
        ('On-Duty', 'On-Duty'),
        ('Industrial visit', 'Industrial visit'),
        ('Testing', 'Testing'),
        ('Study Holiday', 'Study Holiday'),
        ('Common Hostel Holiday', 'Common Hostel Holiday'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    leave_type = models.CharField(max_length=50, choices=LEAVE_TYPES)
    hour_wise = models.BooleanField(default=False)
    half_day = models.BooleanField(default=False)
    from_date = models.DateField()
    to_date = models.DateField()
    leave_reason = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    # Add status field
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"{self.user.username} - {self.leave_type} ({self.from_date} to {self.to_date})"

from django.db import models
from django.contrib.auth.models import User


class HostelDetail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # associate details with user
    hostel_name = models.CharField(max_length=100)
    room_number = models.CharField(max_length=20)
    ROOM_TYPES = [
        ('Single', 'Single'),
        ('Double', 'Double'),
        ('Triple', 'Triple'),
        ('Dormitory', 'Dormitory'),
    ]
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    
    student_name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=50)
    contact_number = models.CharField(max_length=15)
    
    wifi = models.BooleanField(default=False)
    laundry = models.BooleanField(default=False)
    ac = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.hostel_name} Room {self.room_number}"
    
    
class Attendance(models.Model):
    STATUS_CHOICES = (
        ('present', 'Present'),
        ('absent', 'Absent'),
    )
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    
    class Meta:
        unique_together = ('student', 'date')  # Ensures 1 record per student per date

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"

class Leave(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    type = models.CharField(max_length=50)
    address = models.TextField()
    from_date = models.DateField()
    to_date = models.DateField()
    issue_date = models.DateField(auto_now_add=True) 
    def __str__(self):
        return f"{self.student.name} - {self.type}"

