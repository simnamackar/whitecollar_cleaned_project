from django.contrib import admin
from .models import StudentRegistration,CourseRegistration,Course,Login,Faculty
admin.site.register(StudentRegistration)
admin.site.register(CourseRegistration)
admin.site.register(Course)
admin.site.register(Login)
admin.site.register(Faculty)


# Register your models here.
