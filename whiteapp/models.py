from django.db import models
class StudentRegistration(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    gender=models.CharField(max_length=100)
    address=models.TextField()
    email=models.EmailField()
    mobile=models.CharField(max_length=15)

    objects = models.Manager()

    def __str__(self):
        return self.name

class Course(models.Model):
    course_name=models.CharField(max_length=100)
    duration=models.IntegerField()
    fees=models.IntegerField()
    def __str__(self):
        return self.course_name

class CourseRegistration(models.Model):
    student=models.ForeignKey(StudentRegistration,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    join_date=models.DateField()
    def __str__(self):
        return f" {self.student.name}->{self.course.course_name}"

class Login(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    password=models.CharField(max_length=100)
    objects = models.Manager()
    def __str__(self):
        return self.email
class Faculty(models.Model):
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    address=models.TextField()
    mobile=models.CharField(max_length=15)
    designation = models.CharField(max_length=100)
    Qualification=models.CharField(max_length=100)
    def __str__(self):
        return self.name


