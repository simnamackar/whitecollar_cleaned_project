from contextlib import redirect_stderr
from dataclasses import field

from django.contrib import messages
from django.utils import timezone

from email.headerregistry import Address
import stripe
from django.conf import settings
import stripe
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import *




from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse


from .models import *

def tutorial(request):
    return render(request, 'tutorial.html')

def register(request):
    if request.method=="POST":
        name=request.POST.get('name')
        age = request.POST.get('age')
        gender = request.POST.get('sex')
        address = request.POST.get('address')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')

        if not name or not email or not mobile:
            return render(request,'registration.html',{'error':"All fields are required"})

        student=StudentRegistration.objects.create(
            name=name,
            age=age,
            gender=gender,
            address=address,
            email=email,
            mobile=mobile)
        return redirect('courselist',student.id)


        # return HttpResponse(f"""
        #             <h2>Registration Successful!</h2>
        #             <p><b>Name:</b> {name}</p>
        #             <p><b>Age:</b> {age}</p>
        #             <p><b>Sex:</b> {gender}</p>
        #             <p><b>Address:</b> {address}</p>
        #             <p><b>Email:</b> {email}</p>
        #             <p><b>Mobile:</b> {mobile}</p>
        #             <a href='/'>Go back to Home</a>
        #         """)
    return render(request, 'registration.html')

def success(request):
    return render(request, 'success.html')

def show_studentslist(request):
    student=StudentRegistration.objects.all()
    return render(request,'studentlist.html',{'student':student})

def delete_student(request,id):
    student = StudentRegistration.objects.get(id=id)
    student.delete()

    return redirect('studentlist')

def edit_student(request,id):
    student = StudentRegistration.objects.get(id=id)
    if request.method=="POST":
        student.name=request.POST.get('name')
        student.age=request.POST.get('age')
        student.gender=request.POST.get('gender')
        student.address=request.POST.get('address')
        student.email=request.POST.get('email')
        student.mobile=request.POST.get('mobile')
        student.save()
        return redirect('studentlist')
    return render(request, 'editstudent.html', {'student': student})

def Course_list(request,student_id):
    student=get_object_or_404(StudentRegistration,id=student_id)
    course=Course.objects.all()
    return render(request,'courselist.html',{'course':course,'student':student})

def Fullcourse_list(request):

    course=Course.objects.all()
    return render(request,'fullcourselist.html',{'course':course})

def JoinCourse(request,student_id,course_id):
    student=get_object_or_404(StudentRegistration,id=student_id)
    course=get_object_or_404(Course,id=course_id)
    CourseRegistration.objects.create(
        student=student,
        course=course,
        join_date=timezone.now()
    )
    return redirect('payment_page', student_id=student.id, course_id=course.id)

def payment_page(request, student_id, course_id):
    student = StudentRegistration.objects.get(id=student_id)
    course = Course.objects.get(id=course_id)

    context = {
        'student': student,
        'course': course
    }
    return render(request, 'payment.html', context)


def payment_page(request, student_id, course_id):
    student = StudentRegistration.objects.get(id=student_id)
    course = Course.objects.get(id=course_id)

    stripe.api_key = settings.STRIPE_SECRET_KEY


    # Create Stripe Checkout Session
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'inr',
                'product_data': {
                    'name': course.course_name,
                },
                'unit_amount': int(course.fees * 100),  # amount in paise
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url="http://127.0.0.1:8000/payment_success/",
        cancel_url="http://127.0.0.1:8000/payment_cancel/",
    )

    return render(request, "payment.html", {
        "student": student,
        "course": course,
        "checkout_session_id": session.id,
        "stripe_public_key": settings.STRIPE_PUBLISHABLE_KEY
    })

def payment_success(request):
    return render(request, "payment_success.html")

def payment_cancel(request):
    return render(request, "payment_cancel.html")

def signup(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        Login.objects.create(name=name, email=email, password=password)
        messages.success(request, "Account created successfully!")

        return redirect('login')

    return render(request, 'signup.html')

def login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Login.objects.get(email=email, password=password)
            request.session['user_id'] = user.id
            return redirect('home')  # redirect after login
        except Login.DoesNotExist:
            messages.error(request, "Invalid email or password")

    return render(request, 'login.html')

def home(request):
    return render(request, 'home.html')

def Faculty_list(request):
    facultys = Faculty.objects.all()
    return render(request, 'facultylist.html', {'facultys': facultys})
