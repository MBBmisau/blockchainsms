from django.contrib.auth.models import User
from student.models import Student
from django.utils import timezone

students_data = [
    {
        'student_id': 'BCS2024001', 'name': 'Alice Johnson', 'department': 'Computer Science', 'grade': 'Senior',
        'email': 'alice.johnson@university.edu', 'phone': '+1-555-0101', 'address': '123 University Ave',
        'date_of_birth': '2000-03-15',
    },
    {
        'student_id': 'BCS2024002', 'name': 'Brian Smith', 'department': 'Business Administration', 'grade': 'Junior',
        'email': 'brian.smith@university.edu', 'phone': '+1-555-0102', 'address': '456 Business Hall',
        'date_of_birth': '2001-07-22',
    },
    {
        'student_id': 'BCS2024003', 'name': 'Chloe Williams', 'department': 'Electrical Engineering', 'grade': 'Sophomore',
        'email': 'chloe.williams@university.edu', 'phone': '+1-555-0103', 'address': '789 Engineering Quad',
        'date_of_birth': '2002-01-30',
    },
    {
        'student_id': 'BCS2024004', 'name': 'David Brown', 'department': 'Mechanical Engineering', 'grade': 'Senior',
        'email': 'david.brown@university.edu', 'phone': '+1-555-0104', 'address': '321 Mech Eng Building',
        'date_of_birth': '2000-11-08',
    },
    {
        'student_id': 'BCS2024005', 'name': 'Emma Davis', 'department': 'Psychology', 'grade': 'Freshman',
        'email': 'emma.davis@university.edu', 'phone': '+1-555-0105', 'address': '654 Psychology Hall',
        'date_of_birth': '2003-05-18',
    },
    {
        'student_id': 'BCS2024006', 'name': 'Frank Miller', 'department': 'Computer Science', 'grade': 'Junior',
        'email': 'frank.miller@university.edu', 'phone': '+1-555-0106', 'address': '987 CS Building',
        'date_of_birth': '2001-09-12',
    },
    {
        'student_id': 'BCS2024007', 'name': 'Grace Wilson', 'department': 'Biology', 'grade': 'Senior',
        'email': 'grace.wilson@university.edu', 'phone': '+1-555-0107', 'address': '147 Biology Research Center',
        'date_of_birth': '2000-12-03',
    },
    {
        'student_id': 'BCS2024008', 'name': 'Henry Taylor', 'department': 'Mathematics', 'grade': 'Sophomore',
        'email': 'henry.taylor@university.edu', 'phone': '+1-555-0108', 'address': '258 Math Tower',
        'date_of_birth': '2002-02-25',
    },
    {
        'student_id': 'BCS2024009', 'name': 'Isabella Anderson', 'department': 'Business Administration', 'grade': 'Junior',
        'email': 'isabella.anderson@university.edu', 'phone': '+1-555-0109', 'address': '369 Business Complex',
        'date_of_birth': '2001-08-14',
    },
    {
        'student_id': 'BCS2024010', 'name': 'Jack Martinez', 'department': 'Electrical Engineering', 'grade': 'Senior',
        'email': 'jack.martinez@university.edu', 'phone': '+1-555-0110', 'address': '741 Engineering Hall',
        'date_of_birth': '2000-06-09',
    }
]

for student_data in students_data:
    username = student_data['student_id'].lower()
    user = User.objects.create_user(
        username=username,
        email=student_data['email'],
        password='12345',
        first_name=student_data['name'].split()[0],
        last_name=student_data['name'].split()[1]
    )
    
    Student.objects.create(
        user=user,
        student_id=student_data['student_id'],
        name=student_data['name'],
        department=student_data['department'],
        grade=student_data['grade'],
        email=student_data['email'],
        phone=student_data['phone'],
        address=student_data['address'],
        date_of_birth=student_data['date_of_birth'],
        enrollment_date=timezone.now().date()
    )
    print(f"Created student: {student_data['name']}")

print("All students created successfully!")
print("All students have password: 12345")