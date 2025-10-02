from django.urls import path
from . import views
app_name = 'records'
urlpatterns = [
    path('', views.index, name='index'),
    # path('student/<str:student_id>/', views.view_student, name='view_student'),
]
