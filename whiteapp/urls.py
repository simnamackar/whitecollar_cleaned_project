from django.urls import path
from . import views
urlpatterns=[
    path('', views.tutorial, name='home'),
    path('register/', views.register, name='register'),
    path('success/',views.success,name='success'),
    path('studentlist/',views.show_studentslist,name='studentlist'),
    path('deletestudent/<int:id>/',views.delete_student,name='delete_student'),
    path('editstudent/<int:id>/',views.edit_student,name='edit_student'),
    path('courselist/<int:student_id>/',views.Course_list,name='courselist'),
    path('join_course/<int:student_id>/<int:course_id>/',views.JoinCourse,name='join_course'),
    path('payment/<int:student_id>/<int:course_id>/', views.payment_page, name='payment_page'),
    path('payment_success/', views.payment_success, name="payment_success"),
    path('payment_cancel/', views.payment_cancel, name="payment_cancel"),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('home/', views.home, name='home'),
    path('fullcourselist/',views.Fullcourse_list,name='fullcourselist'),
    path('facultylist/',views.Faculty_list,name='facultylist'),



]