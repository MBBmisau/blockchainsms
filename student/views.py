from django.views.generic import TemplateView, ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Avg
from django.shortcuts import get_object_or_404
from .models import Student, Course, Enrollment

class StudentDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'student/student_dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            student = Student.objects.get(user=self.request.user)
            enrollments = Enrollment.objects.filter(student=student).select_related('course')
            
            # Calculate statistics
            total_courses = enrollments.count()
            completed_courses = enrollments.exclude(grade='-').count()
            gpa = self.calculate_gpa(enrollments)
            
            context.update({
                'student': student,
                'enrollments': enrollments,
                'total_courses': total_courses,
                'completed_courses': completed_courses,
                'gpa': gpa,
                'recent_enrollments': enrollments.order_by('-enrollment_date')[:5],
                'current_semester': 'Fall 2024',
            })
        except Student.DoesNotExist:
            pass
            
        return context
    
    def calculate_gpa(self, enrollments):
        graded_enrollments = enrollments.exclude(grade='-')
        if not graded_enrollments:
            return 0.0
        
        grade_points = {
            'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0
        }
        
        total_points = sum(grade_points.get(enrollment.grade, 0) for enrollment in graded_enrollments)
        return round(total_points / len(graded_enrollments), 2)

class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'student/course_list.html'
    context_object_name = 'courses'
    paginate_by = 10
    
    def get_queryset(self):
        return Course.objects.all().order_by('course_code')

class EnrollmentListView(LoginRequiredMixin, ListView):
    model = Enrollment
    template_name = 'student/enrollment_list.html'
    context_object_name = 'enrollments'
    paginate_by = 10
    
    def get_queryset(self):
        student = get_object_or_404(Student, user=self.request.user)
        return Enrollment.objects.filter(student=student).select_related('course').order_by('-enrollment_date')

class StudentProfileView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = 'student/student_profile.html'
    context_object_name = 'student_profile'
    
    def get_object(self):
        return get_object_or_404(Student, user=self.request.user)