# ucs_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Workshop, Registration, MembershipApplication

def home(request):
    return render(request, 'home.html')

def workshop_list(request):
    workshops = Workshop.objects.all()
    return render(request, 'workshops.html', {'workshops': workshops})

# def register_workshop(request, id):
#     workshop = get_object_or_404(Workshop, id=id)
#     if request.method == 'POST':
#         course = request.POST['course']
#         year_level = request.POST['year_level']
#         email = request.POST['email']
#         Registration.objects.create(
#             workshop=workshop,
#             student=request.user,
#             course=course,
#             year_level=year_level,
#             email=email
#         )
#         return redirect('workshops')
#     return render(request, 'ucs_app/register_workshop.html', {'workshop': workshop})

def about_us(request):
    return render(request, 'about_us.html')

def contact_us(request):
    return render(request, 'contact_us.html')

def registration(request):
    if request.method == 'POST':
        course = request.POST['course']
        year_level = request.POST['year_level']
        email = request.POST['email']
        MembershipApplication.objects.create(
            course=course,
            year_level=year_level,
            email=email
        )
        return redirect('home')
    return render(request, 'register.html')