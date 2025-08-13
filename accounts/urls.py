from django.urls import path
from . import views
from .views import custom_login_view, register_view
from django.contrib.auth.views import LogoutView

from django.contrib.auth.views import LogoutView

class CustomLogoutView(LogoutView):
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
urlpatterns = [
    path('login/', views.custom_login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('student/', views.student_index, name='student_index'),
    path('redirect/', views.redirect_after_login, name='redirect_after_login'),

    path('register/', views.register_view, name='register'),
]
