from django.contrib import admin
from django.urls import path, include

from django.contrib.auth import views as auth_views
from student import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('records.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
     # Student Views
    path('student/', views.StudentDashboardView.as_view(), name='student_dashboard'),
    path('student/courses/', views.CourseListView.as_view(), name='course_list'),
    path('student/enrollments/', views.EnrollmentListView.as_view(), name='enrollment_list'),
    path('student/profile/', views.StudentProfileView.as_view(), name='student_profile'),
]
