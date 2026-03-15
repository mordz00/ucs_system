# ucs_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('workshops/', views.workshop_list, name='workshops'),
    # path('workshops/register/<int:id>/', views.register_workshop, name='register_workshop'),
    path('about us/', views.about_us, name='about us'),
    path('contact us/', views.contact_us, name='contact us'),
    path('register/', views.registration, name='register'),

]