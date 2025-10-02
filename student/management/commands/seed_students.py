from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from student.models import Student, Course, Enrollment
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seed the database with sample students and data'

    def handle(self, *args, **kwargs):
        # Create sample students
        students_data = [
            {
                'student_id': 'BCS2024001',
                'name': 'Alice Johnson',
                'department': 'Computer Science',
                'grade': 'Senior',
                'email': 'alice.johnson@university.edu',
                'phone': '+1-555-0101',
                'address': '123 University Ave, Computer Science Dorm',
                'date_of_birth': '2000-03-15',
            },
            {
                'student_id': 'BCS2024002',
                'name': 'Brian Smith',
                'department': 'Business Administration',
                'grade': 'Junior',
                'email': 'brian.smith@university.edu',
                'phone': '+1-555-0102',
                'address': '456 Business Hall, Room 301',
                'date_of_birth': '2001-07-22',
            },
            {
                'student_id': 'BCS2024003',
                'name': 'Chloe Williams',
                'department': 'Electrical Engineering',
                'grade': 'Sophomore',
                'email': 'chloe.williams@university.edu',
                'phone': '+1-555-0103',
                'address': '789 Engineering Quad, ECE Building',
                'date_of_birth': '2002-01-30',
            },
            {
                'student_id': 'BCS2024004',
                'name': 'David Brown',
                'department': 'Mechanical Engineering',
                'grade': 'Senior',
                'email': 'david.brown@university.edu',
                'phone': '+1-555-0104',
                'address': '321 Mech Eng Building, Apt 205',
                'date_of_birth': '2000-11-08',
            },
            {
                'student_id': 'BCS2024005',
                'name': 'Emma Davis',
                'department': 'Psychology',
                'grade': 'Freshman',
                'email': 'emma.davis@university.edu',
                'phone': '+1-555-0105',
                'address': '654 Psychology Hall, Room 102',
                'date_of_birth': '2003-05-18',
            },
            {
                'student_id': 'BCS2024006',
                'name': 'Frank Miller',
                'department': 'Computer Science',
                'grade': 'Junior',
                'email': 'frank.miller@university.edu',
                'phone': '+1-555-0106',
                'address': '987 CS Building, Suite 450',
                'date_of_birth': '2001-09-12',
            },
            {
                'student_id': 'BCS2024007',
                'name': 'Grace Wilson',
                'department': 'Biology',
                'grade': 'Senior',
                'email': 'grace.wilson@university.edu',
                'phone': '+1-555-0107',
                'address': '147 Biology Research Center',
                'date_of_birth': '2000-12-03',
            },
            {
                'student_id': 'BCS2024008',
                'name': 'Henry Taylor',
                'department': 'Mathematics',
                'grade': 'Sophomore',
                'email': 'henry.taylor@university.edu',
                'phone': '+1-555-0108',
                'address': '258 Math Tower, Room 333',
                'date_of_birth': '2002-02-25',
            },
            {
                'student_id': 'BCS2024009',
                'name': 'Isabella Anderson',
                'department': 'Business Administration',
                'grade': 'Junior',
                'email': 'isabella.anderson@university.edu',
                'phone': '+1-555-0109',
                'address': '369 Business Complex, Apt 120',
                'date_of_birth': '2001-08-14',
            },
            {
                'student_id': 'BCS2024010',
                'name': 'Jack Martinez',
                'department': 'Electrical Engineering',
                'grade': 'Senior',
                'email': 'jack.martinez@university.edu',
                'phone': '+1-555-0110',
                'address': '741 Engineering Hall, Suite 505',
                'date_of_birth': '2000-06-09',
            }
        ]

        # Sample courses
        courses_data = [
            {
                'course_code': 'CS101',
                'course_name': 'Introduction to Computer Science',
                'department': 'Computer Science',
                'credits': 4,
                'description': 'Fundamental concepts of computer science and programming'
            },
            {
                'course_code': 'MATH201',
                'course_name': 'Calculus I',
                'department': 'Mathematics',
                'credits': 3,
                'description': 'Differential and integral calculus of single variable functions'
            },
            {
                'course_code': 'BUS301',
                'course_name': 'Business Management',
                'department': 'Business Administration',
                'credits': 3,
                'description': 'Principles of modern business management and leadership'
            },
            {
                'course_code': 'EE201',
                'course_name': 'Circuit Analysis',
                'department': 'Electrical Engineering',
                'credits': 4,
                'description': 'Analysis of electrical circuits and network theorems'
            },
            {
                'course_code': 'BIO101',
                'course_name': 'General Biology',
                'department': 'Biology',
                'credits': 4,
                'description': 'Introduction to biological principles and cellular organization'
            },
            {
                'course_code': 'ME301',
                'course_name': 'Thermodynamics',
                'department': 'Mechanical Engineering',
                'credits': 3,
                'description': 'Principles of energy conversion and thermodynamic systems'
            },
            {
                'course_code': 'PSY101',
                'course_name': 'Introduction to Psychology',
                'department': 'Psychology',
                'credits': 3,
                'description': 'Basic concepts and methods in psychological science'
            },
            {
                'course_code': 'CS301',
                'course_name': 'Data Structures',
                'department': 'Computer Science',
                'credits': 4,
                'description': 'Advanced data structures and algorithm analysis'
            }
        ]

        self.stdout.write('Creating sample students...')
        
        # Create users and students
        for student_data in students_data:
            # Create user account
            username = student_data['student_id'].lower()
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': student_data['email'],
                    'first_name': student_data['name'].split()[0],
                    'last_name': student_data['name'].split()[1],
                    'is_active': True
                }
            )
            if created:
                user.set_password('12345')
                user.save()
                self.stdout.write(f'Created user: {username}')

            # Create student profile
            student, created = Student.objects.get_or_create(
                student_id=student_data['student_id'],
                defaults={
                    'user': user,
                    'name': student_data['name'],
                    'department': student_data['department'],
                    'grade': student_data['grade'],
                    'email': student_data['email'],
                    'phone': student_data['phone'],
                    'address': student_data['address'],
                    'date_of_birth': student_data['date_of_birth'],
                    'enrollment_date': timezone.now().date(),
                }
            )
            if created:
                self.stdout.write(f'Created student: {student.name} ({student.student_id})')

        # Create courses
        self.stdout.write('Creating sample courses...')
        courses = []
        for course_data in courses_data:
            course, created = Course.objects.get_or_create(
                course_code=course_data['course_code'],
                defaults=course_data
            )
            if created:
                courses.append(course)
                self.stdout.write(f'Created course: {course.course_code} - {course.course_name}')

        # Create some sample enrollments
        self.stdout.write('Creating sample enrollments...')
        students = Student.objects.all()
        
        # Enrollment data with grades
        enrollment_patterns = [
            {'courses': ['CS101', 'MATH201', 'BIO101'], 'grades': ['A', 'B', 'A']},
            {'courses': ['BUS301', 'MATH201', 'PSY101'], 'grades': ['B', 'A', 'C']},
            {'courses': ['EE201', 'MATH201', 'CS101'], 'grades': ['A', 'B', 'B']},
            {'courses': ['ME301', 'MATH201', 'BIO101'], 'grades': ['A', 'A', 'B']},
            {'courses': ['PSY101', 'BUS301'], 'grades': ['A', 'B']},
            {'courses': ['CS301', 'MATH201'], 'grades': ['B', 'A']},
            {'courses': ['BIO101', 'PSY101', 'BUS301'], 'grades': ['A', 'B', 'C']},
            {'courses': ['EE201', 'CS101'], 'grades': ['A', 'A']},
            {'courses': ['BUS301', 'PSY101'], 'grades': ['B', 'B']},
            {'courses': ['CS301', 'EE201', 'MATH201'], 'grades': ['A', 'B', 'A']},
        ]

        for i, student in enumerate(students):
            pattern = enrollment_patterns[i % len(enrollment_patterns)]
            for j, course_code in enumerate(pattern['courses']):
                try:
                    course = Course.objects.get(course_code=course_code)
                    enrollment, created = Enrollment.objects.get_or_create(
                        student=student,
                        course=course,
                        defaults={
                            'grade': pattern['grades'][j] if j < len(pattern['grades']) else 'B',
                            'semester': 'Fall 2024'
                        }
                    )
                    if created:
                        self.stdout.write(f'Enrolled {student.name} in {course.course_name}')
                except Course.DoesNotExist:
                    self.stdout.write(f'Course {course_code} not found')

        self.stdout.write(
            self.style.SUCCESS('Successfully seeded database with sample data!')
        )
        self.stdout.write('All students have password: 12345')