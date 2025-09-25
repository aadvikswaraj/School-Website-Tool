from unicodedata import name
from django.urls import path
from . import api_views as views

urlpatterns = [
    path('admission-enquiry/mark-seen/', views.mark_admission_enquiry_seen, name='mark_admission_enquiry_seen_api'),
    path('contact-alert/mark-seen/', views.mark_contact_alert_seen, name='mark_contact_alert_seen_api'),
    path('gallary/delete-file/', views.delete_gallary_file, name='delete_gallary_file_api'),
    path('gallary-group/delete/', views.delete_gallary_group, name='delete_gallary_group_api'),
    path('notice/delete/', views.delete_notice, name='delete_notice_api'),
    path('notice/get-views/', views.get_notice_views, name='get_notice_views_api'),
    path('static-page/delete/', views.delete_static_page, name='delete_static_page_api'),
    path('static-page/get-views/', views.get_static_page_views, name='get_static_page_views_api'),
    path('admin/delete/', views.delete_admin, name='delete_admin_api'),
    path('admin/session/logout/', views.logout_admin_session, name='logout_admin_session_api'),
    path('admin/session/logout-all/', views.logout_all_admin_session, name='logout_all_admin_session_api'),
    path('home-slide/delete/', views.delete_home_slide, name='delete_home_slide_api')
]