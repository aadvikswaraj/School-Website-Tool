from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='admin_home'),
    path('login/', views.login, name='admin_login'),
    path('signout/', views.signout, name='admin_signout'),
    path('my-profile/', views.my_profile, name='admin_my_profile'),
    path('my-profile/change-password/', views.change_password, name='admin_my_profile_change_password'),
    
    path('admission-enquires/', views.manage_admission_enquires, name='admin_manage_admission_enquires'),
    
    path('contact-alerts/', views.manage_contact_alerts, name='admin_manage_contact_alerts'),
    
    path('static-pages/', views.manage_static_pages, name='admin_manage_static_pages'),
    path('static-pages/add/', views.add_static_page, name='admin_add_static_page'),
    path('static-pages/preview/<int:id>/', views.preview_static_page, name='admin_preview_static_page'),
    path('static-pages/edit/<int:id>/', views.edit_static_page, name='admin_edit_static_page'),
    
    path('gallary/', views.manage_gallary, name='admin_manage_gallary'),
    path('gallary/add/', views.add_gallary_file, name='admin_add_gallary_file'),
    path('gallary/preview/<int:id>/', views.preview_gallary_file, name='admin_preview_gallary_file'),
    path('gallary/edit/<int:id>/', views.edit_gallary_file, name='admin_edit_gallary_file'),
    
    path('gallary-groups/', views.manage_gallary_groups, name='admin_manage_gallary_groups'),
    path('gallary-groups/add/', views.add_gallary_group, name='admin_add_gallary_group'),
    path('gallary-groups/preview/<int:id>/', views.preview_gallary_group, name='admin_preview_gallary_group'),
    path('gallary-groups/edit/<int:id>/', views.edit_gallary_group, name='admin_edit_gallary_group'),
    
    path('notices/', views.manage_notices, name='admin_manage_notices'),
    path('notices/preview/<int:id>/', views.preview_notice, name='admin_preview_notice'),
    path('notices/add/', views.add_notice, name='admin_add_notice'),
    path('notices/edit/<int:id>/', views.edit_notice, name='admin_edit_notice'),
    
    path('admins/', views.manage_admins, name='admin_manage_admins'),
    path('admins/preview/<int:id>/', views.preview_admin, name='admin_preview_admin'),
    path('admins/add/', views.add_admin, name='admin_add_admin'),
    path('admins/edit/<int:id>/', views.edit_admin, name='admin_edit_admin'),
    path('admins/change-password/<int:id>/', views.change_password_admin, name='admin_change_password_admin'),
    path('admins/sessions/<int:id>/', views.manage_admin_sessions, name='admin_manage_admin_sessions'),
    
    path('home-slides/', views.manage_home_slides, name='admin_manage_home_slides'),
    path('home-slides/add/', views.add_home_slide, name='admin_add_home_slide'),
    path('home-slides/edit/<int:id>/', views.edit_home_slide, name='admin_edit_home_slide'),
        
    path('school-info/', views.edit_school_info, name='admin_school_info'),
    
    path('pages-views/', views.pages_views, name='admin_pages_views'),
    path('pages-views/static/<int:id>/', views.static_page_views, name='admin_static_page_views'),
    path('pages-views/notices/<int:id>/', views.notice_views, name='admin_notice_views'),
    path('pages-views/<str:page_type>/', views.page_views, name='admin_page_views'),
]