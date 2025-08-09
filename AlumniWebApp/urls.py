from django.urls import path

from . import views

urlpatterns = [
    # Public URLs
    path('', views.alumni_home, name='alumni_home'),
    path('login/', views.alumni_login, name='alumni_login'),
    path('register/', views.alumni_register, name='alumni_register'),
    # Alumni URLs
    path('dashboard/', views.alumni_dashboard, name='alumni_dashboard'),
    # Admin URLs
    path('registration/list/', views.registration_list_view, name='registration_list_view'),
    path('registration/approve/<int:alumni_id>/', views.approve_alumni, name='approve_alumni'),
    path('registration/reject/<int:alumni_id>/', views.reject_alumni, name='reject_alumni'),

]