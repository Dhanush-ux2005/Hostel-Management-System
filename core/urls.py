from django.urls import path
from . import views

app_name = "core"

urlpatterns = [

    # === STUDENT ROUTES ===
    path('home/', views.student_index, name='student_index'),  # Home/Dashboard
    path('leave-request/', views.student_leave_request, name='student_leave_request'),
    path('gatepass/<int:leave_id>/', views.generate_gatepass, name='generate_gatepass'),
    path('gatepass/<str:username>/', views.student_gatepass, name='student_gatepass'),
path('forms-general/', views.student_form_view, name='student_forms_general'),
    path('forms-info/', views.student_forms_info, name='student_forms_info'),
     path('hostel-details/', views.hostel_detail_view, name='student_hostel_details'),
     path('request-info/', views.student_request_info, name='student_request_info'),
    path('submit-profile/', views.profileformsubmit, name='profileformsubmit'),
    path('api/get-students/', views.get_students, name='get_students'),
   path('hostels/', views.hostel_list_view, name='hostel_list'),
    path('students/', views.student_profiles, name='student_profiles'),
 path('', views.admin_index_main, name='admin_index_main'),  # THIS line handles /accounts/warden/
    path('attendance/', views.admin_attendance, name='admin_attendance'),
    path('index/', views.admin_index_main, name='admin_index_main'),
    path('request-history/', views.admin_request_history, name='admin_request_history'),
    path('request-queue/', views.admin_request_queue, name='admin_request_queue'),
path('request/<int:leave_id>/<str:action>/', views.update_leave_status, name='update_leave_status'),
path('attendance-report/', views.attendance_report, name='attendance_report'),

]
