from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('gallary/<str:gallary_type>/', views.gallary, name='gallary'),
    path('admission-enquiry/', views.admission_enquiry, name='admission_enquiry'),
    path('contact/', views.contact, name='contact'),
    path('pay-fees/', views.pay_fees, name='pay-fees'),
    path('notices/', views.notices, name='notices'),
    path('notices/<int:id>/', views.notice, name='notice'),
    path('developer-contact/', views.developer_contact, name='developer_contact'),
    path('<str:slug>/', views.static_page, name='static_page')
]