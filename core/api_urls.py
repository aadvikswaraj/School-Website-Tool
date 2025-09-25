from django.urls import path
from . import api_views as views

urlpatterns = [
    path('contact/', views.contact, name="contact_api"),
    path('admission-enquiry/', views.admission_enquiry, name="admission_enquiry_api")
]