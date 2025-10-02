from django.db import models
import hashlib, json
class Student(models.Model):
    student_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    department = models.CharField(max_length=200, blank=True)
    grade = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.student_id} - {self.name}"

class Block(models.Model):
    index = models.PositiveIntegerField()
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='blocks')
    timestamp = models.DateTimeField(auto_now_add=True)
    previous_hash = models.CharField(max_length=128)
    hash = models.CharField(max_length=128)
    data = models.JSONField()
    def __str__(self):
        return f"Block {self.index} for {self.student.student_id}"

# helper to create a new block (a simple append-only ledger)
def create_block_for_student(student):
    last = Block.objects.filter(student=student).order_by('-index').first()
    index = last.index + 1 if last else 1
    data = {
        'student_id': student.student_id,
        'name': student.name,
        'department': student.department,
        'grade': student.grade,
    }
    prev_hash = last.hash if last else '0'*64
    content = f"{index}{student.student_id}{json.dumps(data, sort_keys=True)}{prev_hash}"
    h = hashlib.sha256(content.encode()).hexdigest()
    block = Block.objects.create(index=index, student=student, previous_hash=prev_hash, hash=h, data=data)
    return block
