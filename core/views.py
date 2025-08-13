from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student, LeaveRequest 
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
# === STUDENT VIEWS ===
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import StudentProfile

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import StudentProfile

@login_required
def student_index(request):
    user = request.user
    try:
        # Try fetching using the related user field first
        profile = StudentProfile.objects.get(user=user)
    except StudentProfile.DoesNotExist:
        # Fallback: use username as roll_number
        profile = StudentProfile.objects.filter(roll_number=user.username).first()

    return render(request, 'student/studentindex.html', {'student_profile': profile})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import LeaveRequestForm
from django.contrib import messages
from .forms import LeaveRequestForm 
@login_required
def student_leave_request(request):
    if request.method == "POST":
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.user = request.user
            leave_request.save()
            messages.success(request, 'Leave request applied successfully!')
            form = LeaveRequestForm()
            # Optionally, add a success message
            return redirect('core:student_index')
    else:
        form = LeaveRequestForm()

    return render(request, 'student/student_leave_request.html', {'form': form})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import StudentProfileForm
from .models import StudentProfile

@login_required
def student_forms_info(request):
    # Try to get existing StudentProfile for logged-in user
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        # Bind form to POST data and existing instance if any
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            student_profile = form.save(commit=False)
            student_profile.user = request.user  # link profile to logged-in user
            student_profile.save()
            return redirect('core:student_index')  # Adjust to your dashboard or success page
    else:
        # For GET request, show form with existing data or blank
        form = StudentProfileForm(instance=profile)

    return render(request, 'student/students-forms-info.html', {'form': form, 'profile': profile})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import HostelDetail
from .forms import HostelDetailForm

@login_required
def hostel_detail_view(request):
    try:
        # Try to get existing details for this user
        instance = HostelDetail.objects.get(user=request.user)
    except HostelDetail.DoesNotExist:
        instance = None

    if request.method == 'POST':
        form = HostelDetailForm(request.POST, instance=instance)
        if form.is_valid():
            hostel_detail = form.save(commit=False)
            hostel_detail.user = request.user
            hostel_detail.save()
            return redirect('student:student_hostel_details')  # redirect to same page or a success page
    else:
        form = HostelDetailForm(instance=instance)

    return render(request, 'student/student_hostel_details.html', {'form': form})

def student_request_info(request):
    return render(request, 'student/student_request_info.html')  # ✔ fixed filename (no spaces)


from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from .models import LeaveRequest, StudentProfile
from django.utils import timezone

def student_gatepass(request, username):
    # Get the user
    user = get_object_or_404(User, username=username)
    
    # Get the student profile linked to the user
    student = get_object_or_404(StudentProfile, user=user)

    # Get the most recent accepted leave request
    leave = LeaveRequest.objects.filter(
        user=user,
        status='accepted'
    ).order_by('-from_date').first()

    if not leave:
        context = {
            'message': 'No accepted leave requests found.',
            'student': student,
        }
        return render(request, 'student/student_gatepass.html', context)

    context = {
        'student': student,
        'leave': leave,
        'issue_date': timezone.now().date(),
    }
    return render(request, 'student/student_gatepass.html', context)

from django.shortcuts import render
from django.contrib import messages
from datetime import datetime
from .models import StudentProfile, Attendance

def admin_attendance(request):
    students = None
    attendance_data = {'student_status': {}}
    selected_date = None
    selected_year = None

    if request.method == 'POST':
        selected_date_str = request.POST.get('attendance_date')
        selected_year = request.POST.get('year')

        if selected_date_str:
            try:
                selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
            except ValueError:
                messages.error(request, "Invalid date format.")
                selected_date = None

        if 'filter' in request.POST and selected_date and selected_year:
            students = StudentProfile.objects.filter(year=selected_year).order_by('roll_number')
            attendance_records = Attendance.objects.filter(date=selected_date, student__year=selected_year)
            for record in attendance_records:
                attendance_data['student_status'][record.student.id] = record.status

        elif 'save' in request.POST and selected_date and selected_year:
            students = StudentProfile.objects.filter(year=selected_year)
            for student in students:
                status = request.POST.get(f'attendance_{student.id}')
                if status in ['present', 'absent']:
                    Attendance.objects.update_or_create(
                        student=student,
                        date=selected_date,
                        defaults={'status': status}
                    )
            messages.success(request, "Attendance saved successfully.")
            attendance_records = Attendance.objects.filter(date=selected_date, student__year=selected_year)
            for record in attendance_records:
                attendance_data['student_status'][record.student.id] = record.status
            students = StudentProfile.objects.filter(year=selected_year).order_by('roll_number')

    context = {
        'students': students,
        'selected_date': selected_date,
        'selected_year': selected_year,
        'attendance_data': attendance_data,
    }
    return render(request, 'warden/adminattendance.html', context)

from core.models import LeaveRequest  # Import your model

def admin_index_main(request):
    pending_count = LeaveRequest.objects.filter(status='pending').count()
    return render(request, 'warden/adminindexmain.html', {
        'pending_count': pending_count
    })

from core.models import LeaveRequest

def admin_request_history(request):
    leave_requests = LeaveRequest.objects.select_related('user').order_by('-submitted_at')
    return render(request, 'warden/adminrequesthistory.html', {
        'leave_requests': leave_requests
    })


# === PROFILE FORM HANDLER ===

@csrf_exempt  # Remove this if you use {% csrf_token %} in your form
def profileformsubmit(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        # Save or process form data here

        return HttpResponse("Form submitted successfully.")
    return HttpResponse("Invalid request.")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from django.utils.timezone import now
from .models import LeaveRequest, StudentProfile  # adjust import based on your structure

@login_required
def generate_gatepass(request, leave_id):
    leave = get_object_or_404(LeaveRequest, id=leave_id, user=request.user)

    if request.status != 'accepted':
        return render(request, 'error.html', {'message': 'Gate pass can only be generated for accepted leaves.'})

    student = get_object_or_404(StudentProfile, user=leave.user)

    context = {
        'leave': leave,
        'student': student,
        'issue_date': now().date(),
        'gatepass_data': {
            'username': request.user.username,
            'message': 'Your gate pass is ready for download.'
        }
    }
    return render(request, 'student/student_gatepass.html', context)


from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data['usertype']  # store usertype here temporarily
            user.save()
            login(request, user)
            # Redirect based on usertype
            if user.first_name == 'student':
                return redirect('student:student_index')
            elif user.first_name == 'warden':
                return redirect('warden:admin_indexmain')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

from django.shortcuts import render, redirect
from .forms import StudentDetailForm

def student_form_view(request):
    if request.method == 'POST':
        form = StudentDetailForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('student_forms_general')  
    else:
        form = StudentDetailForm()

    return render(request, 'student/students-forms-general.html', {'form': form})

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import LeaveRequest

@login_required
def student_request_info(request):
    # Get all leave requests of the logged-in user
    leave_requests = LeaveRequest.objects.filter(user=request.user).order_by('-submitted_at')
    return render(request, 'student/student_request_info.html', {'leave_requests': leave_requests})

from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from core.models import StudentProfile
import json
from datetime import date

@login_required
def get_students(request):
    students = StudentProfile.objects.select_related('user').all()
    data = []
    for student in students:
        data.append({
            'id': student.user.id,
            'roll_number': student.roll_number,
            'name': f"{student.firstname} {student.lastname}",
            'year': student.year,
            'department': student.department,
            'hostel': student.hostel_name,
            'room': student.room_number,
        })
    return JsonResponse(data, safe=False)
from django.shortcuts import render
from .models import Attendance

def attendance_report(request):
    attendance_records = Attendance.objects.all().order_by('-date')  # Recent first

    context = {
        'attendance_records': attendance_records,
    }

    return render(request, 'warden/attendance_report.html', context)

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import LeaveRequest

@login_required
def admin_request_queue(request):
    query = request.GET.get('query', '')
    status_filter = request.GET.get('status', '')
    from_date = request.GET.get('from_date', '')
    to_date = request.GET.get('to_date', '')

    leaves = LeaveRequest.objects.all().order_by('-submitted_at')

    if query:
        leaves = leaves.filter(user__username__icontains=query)
    if status_filter:
        leaves = leaves.filter(status=status_filter)
    if from_date:
        leaves = leaves.filter(from_date__gte=from_date)
    if to_date:
        leaves = leaves.filter(to_date__lte=to_date)

    context = {
        'leaves': leaves,
        'query': query,
        'status_filter': status_filter,
        'from_date': from_date,
        'to_date': to_date,
    }
    return render(request, 'warden/adminrequestqueue.html', context)

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from twilio.rest import Client
from .models import LeaveRequest  # or your actual LeaveRequest model import


def send_sms(to_number, message):
    try:
        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=message,
            from_=settings.TWILIO_PHONE_NUMBER,
            to=to_number
        )
        return True
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return False


def update_leave_status(request, leave_id, action):
    leave = get_object_or_404(LeaveRequest, id=leave_id)

    if action not in ['accept', 'reject']:
        messages.error(request, "Invalid action.")
        return redirect('core:admin_request_queue')  

    # Update leave status
    if action == 'accept':
        leave.status = 'accepted'
    else:
        leave.status = 'rejected'
    leave.save()

    # Prepare message
    status_text = "accepted" if action == 'accept' else "rejected"
    sms_message = f"Hello {leave.user.username}, your leave request from {leave.from_date} to {leave.to_date} has been {status_text}."
    email_subject = f"Leave Request {status_text.capitalize()}"
    email_message = f"Dear {leave.user.username},\n\nYour leave request submitted on {leave.submitted_at.strftime('%Y-%m-%d')} has been {status_text}.\n\nRegards,\nHostel Management"

    # Get user's mobile and email from profile
    profile = leave.user.studentprofile

    # Send SMS
    sms_sent = send_sms(profile.mobile, sms_message)

    # Send Email
    try:
        send_mail(
            subject=email_subject,
            message=email_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[profile.email],
            fail_silently=False,
        )
        email_sent = True
    except Exception as e:
        print(f"Error sending email: {e}")
        email_sent = False

    # Add messages to display feedback
    if sms_sent and email_sent:
        messages.success(request, "Leave status updated. SMS and email sent successfully.")
    elif sms_sent:
        messages.warning(request, "Leave status updated. SMS sent, but email failed.")
    elif email_sent:
        messages.warning(request, "Leave status updated. Email sent, but SMS failed.")
    else:
        messages.warning(request, "Leave status updated, but failed to send SMS and email.")

    return redirect('core:admin_request_queue')  # Replace with your actual URL name

from django.shortcuts import render
from .models import HostelDetail

def hostel_list_view(request):
    hostels = HostelDetail.objects.all()
    return render(request, 'warden/admin_hostel.html', {'hostels': hostels})
from django.shortcuts import render, redirect
from .models import StudentProfile

def student_profiles(request):
    if request.method == 'POST':
        roll_number = request.POST.get('save')  # comes from button's value
        if roll_number:
            try:
                student = StudentProfile.objects.get(roll_number=roll_number)
                student.firstname = request.POST.get(f'firstname_{roll_number}')
                student.lastname = request.POST.get(f'lastname_{roll_number}')
                student.year = request.POST.get(f'year_{roll_number}')
                student.department = request.POST.get(f'department_{roll_number}')
                student.email = request.POST.get(f'email_{roll_number}')
                student.mobile = request.POST.get(f'mobile_{roll_number}')
                student.save()
            except StudentProfile.DoesNotExist:
                pass
        return redirect('core:student_profiles')  # reload after save

    students = StudentProfile.objects.all()
    return render(request, 'warden/student_profiles.html', {'students': students})
