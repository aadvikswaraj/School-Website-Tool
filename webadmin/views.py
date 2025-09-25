import json
import math
import pytz
from datetime import datetime, timedelta
from django.utils.timezone import localtime
from django.shortcuts import redirect, render
from bdps.errors import admin_error_403, error_405, error_404, redirect_admin_login
from password_hashing.password_hashing_checking_1 import password_maker_checker
from frm_vldn.basic_frm_vldn import count_chars, validate_boolean, validate_id
from .api_views import check_admin_loggedin, set_admin_login_session, update_admin_login_session
from core.models import Admins, Admins_Sessions, Admission_Enquiries, Contacts, Gallary, Gallary_Groups, Home_Slides, Notices, Pages_Views, Static_Pages
from frm_vldn import admin_frm_vldn, notice_frm_vldn, gallary_group_frm_vldn, gallary_file_frm_vldn, static_page_frm_vldn, home_slide_frm_vldn, school_info_frm_vldn
from frm_vldn.basic_frm_vldn import validate_file, validate_image
from bdps.settings import MEDIA_URL, admin_permissions
from bdps.json_utils_path import indian_states_path
from custom_filters.custom_filters_1 import remove_extraspaces
from django.contrib import messages
from bdps.settings import gallary_types
from bdps.json_utils_path import school_info_path, admin_dtls_path
from core.views import tempresp
from django.db.models import Q
from django.contrib.sessions.backends.db import SessionStore

def admin_tempresp(request, permission:str=None):
    context = {'login_profile':{'loggedin':False, 'permitted':True}}
    loggedin_resp = check_admin_loggedin(request)
    if loggedin_resp['found']:
        context['login_profile']['loggedin'] = True
        context['login_profile'].update({
            'admin_id':loggedin_resp['admin_id'],
            'username':loggedin_resp['username'],
            'name': loggedin_resp['name'],
            'phone': loggedin_resp['phone'],
            'permissions': loggedin_resp['permissions']
        })  
        if permission and permission not in loggedin_resp['permissions'] and 'superadmin' not in loggedin_resp['permissions']:
            context['login_profile']['permitted'] = False
    return context

def validate_login_frm(username, password):
    resp = {'correct':False}
    if admin_frm_vldn.validate_username(username) == 'success' and admin_frm_vldn.validate_password(password) == 'success':
        resp['correct'] = True
    return resp

def login(request):
    context = admin_tempresp(request)
    if request.method == 'GET':
        redirect_url = request.GET.get('redirect', '/admin/')
        if redirect_url == '': redirect_url = '/admin/'
        if context['login_profile']['loggedin']:
            return redirect(redirect_url)
        return render(request, 'admin/login/login-v1.html', {'redirect':redirect_url})
    elif request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        redirect_url = request.POST.get('redirect', '/admin/')
        if validate_login_frm(username=username, password=password)['correct'] == True:
            err = ''
            with open(admin_dtls_path, 'r') as fp:
                file_user = json.load(fp)
            if file_user['username'].lower() == username.lower():
                if not password_maker_checker(password, file_user['password']).check_password():
                    password = ''
                    err = 'Your password is incorrect.'
                else:
                    set_admin_login_session(
                        request=request,
                        admin_id='root',
                        username=username.lower(),
                        name=file_user['name'],
                        phone='',
                        permissions=['superadmin']
                    )
                    if redirect_url == '': redirect_url = '/admin/'
                    return redirect(redirect_url)
            else: 
                admin_db = Admins.objects.filter(username=username, is_active=True).values('id', 'name', 'phone', 'email', 'password', 'permissions', 'is_superadmin').first()
                if not admin_db:
                    err = 'Admin don\'t exists.'
                    username = ''
                    password = ''
                elif admin_db['password'] != password_maker_checker(password).make_password():
                    password = ''
                    err = 'Your password is incorrect.'
                else:
                    if not admin_db['permissions']:
                        admin_db['permissions'] = []
                    if admin_db['is_superadmin']:
                        admin_db['permissions'].append('superadmin')
                    set_admin_login_session(
                        request=request,
                        admin_id=admin_db['id'],
                        username=username.lower(),
                        name=admin_db['name'],
                        phone=admin_db['phone'],
                        permissions=admin_db['permissions']
                    )
                    if redirect_url == '': redirect_url = '/admin/'
                    return redirect(redirect_url)
        else:
            return redirect('/admin/login/')
        return render(request, 'admin/login/login-v1.html', {'username':username, 'password':password, 'redirect':redirect_url, 'err':err})
    else:
        return error_405()

def signout(request):
    if request.method == 'GET':
        resp = redirect('/admin/login/')
        try:
            request.session.flush()
        except:
            resp.delete_cookie('sessionid')
        return resp
    else:
        return error_404()

def home(request):
    context = admin_tempresp(request)
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())   
        context['counts'] = {}
        is_superadmin = 'superadmin' in context['login_profile']['permissions']
        if 'view_admission_enquiry' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['admission_enquires'] = Admission_Enquiries.objects.filter(is_seen=False).count()
        
        if 'view_contact_alert' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['contact_alerts'] = Contacts.objects.filter(is_seen=False).count()
        
        if 'view_static_page' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['static_pages'] = Static_Pages.objects.filter(is_active=True).count()
        
        if 'view_gallary' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['gallary'] = Gallary.objects.filter(is_active=True).count()
        
        if 'view_gallary_group' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['gallary_groups'] = Gallary_Groups.objects.filter(is_active=True).count()
        
        if 'view_notice' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['notices'] = Notices.objects.filter(timestamp__gte=localtime()-timedelta(days=30)).count()
        
        if 'view_slide' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['home_slides'] = Home_Slides.objects.filter(is_active=True).count()
        
        if 'view_admin' in context['login_profile']['permissions'] or is_superadmin:
            context['counts']['admins'] = Admins.objects.filter(is_active=True).count()
        
        today_date = localtime()
        if is_superadmin:
            pages_views_upto = 30
            fetch_date_after = today_date - timedelta(days=pages_views_upto-1)
            context['counts']['pages_views'] = Pages_Views.objects.filter(
                timestamp__gte=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC),
            ).count()
            pay_fees_clicks_upto = 30
            days_list = list(range(0, pay_fees_clicks_upto))
            context['pay_fees_chart'] = {'days':days_list, 'data':[]}
            for i in days_list:
                fetch_date = today_date-timedelta(days=i)
                fetch_date_after = today_date-timedelta(days=i-1)
                context['pay_fees_chart']['data'].append(
                Pages_Views.objects.filter(
                    type='pay_fees',
                    timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC),
                    timestamp__lt=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC)
                ).count())
        
        if 'view_admission_enquiry' in context['login_profile']['permissions'] or is_superadmin:
            admission_enquiry_upto = 30
            days_list = list(range(0, admission_enquiry_upto))
            context['admission_enquires_chart'] = {'days':days_list, 'data':[]}
            for i in days_list:
                fetch_date = today_date-timedelta(days=i)
                fetch_date_after = today_date-timedelta(days=i-1)
                context['admission_enquires_chart']['data'].append(
                Admission_Enquiries.objects.filter(
                    timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC),
                    timestamp__lt=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC)
                ).count())
                context['admission_enquires_chart']['data']
        
        if 'view_contact_alert' in context['login_profile']['permissions'] or is_superadmin:
            contact_alert_upto = 30
            days_list = list(range(0, contact_alert_upto))
            context['contact_alerts_chart'] = {'days':days_list, 'data':[]}
            for i in days_list:
                fetch_date = today_date-timedelta(days=i)
                fetch_date_after = today_date-timedelta(days=i-1)
                context['contact_alerts_chart']['data'].append(
                Contacts.objects.filter(
                    timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC),
                    timestamp__lt=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC)
                ).count())
                context['contact_alerts_chart']['data']
        return render(request, 'admin/home/home-v1.html', context)
    else:
        return error_405()

def my_profile(request):
    context = admin_tempresp(request)
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        
        with open(admin_dtls_path, 'r') as fp:
                file_user = json.load(fp)
        
        if file_user['username'].lower() == str(context['login_profile']['admin_id']).lower():
            context['is_file_user'] = True
        else: 
            admin_db = Admins.objects.filter(id=context['login_profile']['admin_id']).values(
            'name', 'username', 'phone', 'email', 'is_superadmin', 'permissions', 'city', 'state', 'timestamp').first()
            
            if not admin_db['email']:
                admin_db['email'] = 'NA'

            if not admin_db['permissions']:
                admin_db['permissions'] = 'NA'
            else:
                permissions = ''
                for i in admin_db['permissions']:
                    if permissions != '':
                        permissions += ', '+admin_permissions[i]
                    else:
                        permissions += admin_permissions[i]
                admin_db['permissions'] = permissions

            address = []
            if admin_db['city']:
                address.append(admin_db['city'])
            if admin_db['state']:
                address.append(admin_db['state'])
            address.append('India')
            admin_db['address'] = ', '.join(address)
            context['admin'] = admin_db
        return render(request, 'admin/my-profile/my-profile-v1.html', context)
    else:
        return error_405()

def change_password(request):
    context = admin_tempresp(request)
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        
        with open(admin_dtls_path, 'r') as fp:
                file_user = json.load(fp)
        
        if file_user['username'].lower() == str(context['login_profile']['admin_id']).lower():
            context['is_file_user'] = True
        return render(request, 'admin/my-profile/change-password-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        if admin_frm_vldn.validate_password(current_password) == 'success' and\
        admin_frm_vldn.validate_password(new_password) == 'success':
            profile_db = Admins.objects.filter(id=context['login_profile']['admin_id'], is_active=True).values('password').first()
            if profile_db and password_maker_checker(current_password, profile_db['password']).check_password():
                Admins.objects.filter(id=context['login_profile']['admin_id'], is_active=True).update(
                    password=password_maker_checker(new_password).make_password()
                )
                sessions_db = Admins_Sessions.objects.filter(admin__id=context['login_profile']['admin_id']).values('session__session_key')
                for session_db in sessions_db:
                    SessionStore(session_db['session__session_key']).delete()
                messages.add_message(request, messages.SUCCESS, 'Password has been changed successfully.')
                return redirect('/admin/my-profile/change-password/')
        messages.add_message(request, messages.ERROR, 'There was some error occured while changing password.')
        return redirect('/admin/my-profile/change-password/')
    else:
        return error_405()

def manage_admission_enquires(request):
    context = admin_tempresp(request, 'view_admission_enquiry')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        is_unread = request.GET.get('is_unread', '')
        if is_unread == 'on':
            is_unread = True
        else:
            is_unread = False
        query_params = {}

        if count_chars(query) != 0:
            query_params['phone__icontains'] = query
        else:
            query = ''
        
        if is_unread:
            query_params['is_seen'] = False

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_enquires = Admission_Enquiries.objects.all().count()
        no_of_pages = math.ceil(no_of_enquires/items_per_page)     
        if no_of_enquires != 0 and page > no_of_pages:
            return error_404()
        if no_of_enquires != 0:
            enquires_db = Admission_Enquiries.objects.filter(**query_params).values('id', 'student_name', 'grade', 'phone', 'email', 'is_seen', 'timestamp').order_by('-timestamp')[(page-1)*items_per_page:page*items_per_page]
        else:
            enquires_db = []
        for enquiry_db in enquires_db:
            if not enquiry_db['email']:
                enquiry_db['email'] = 'NA'
        context.update({'enquires':enquires_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'is_unread':is_unread, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/admission-enquires/manage-admission-enquires-v1.html', context)
    else:
        return error_405()

def manage_contact_alerts(request):
    context = admin_tempresp(request, 'view_contact_alert')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        is_unread = request.GET.get('is_unread', '')
        if is_unread == 'on':
            is_unread = True
        else:
            is_unread = False
        query_params = {}

        if count_chars(query) != 0:
            query_params['phone__icontains'] = query
        else:
            query = ''
        
        if is_unread:
            query_params['is_seen'] = False

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_contacts = Contacts.objects.all().count()
        no_of_pages = math.ceil(no_of_contacts/items_per_page)     
        if no_of_contacts != 0 and page > no_of_pages:
            return error_404()
        if no_of_contacts != 0:
            contacts_db = Contacts.objects.filter(**query_params).values('id', 'name', 'phone', 'email', 'message', 'is_seen', 'timestamp')[(page-1)*items_per_page:page*items_per_page]
        else:
            contacts_db = []
        context.update({'contacts':contacts_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'is_unread':is_unread, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/contact-alerts/manage-contact-alerts-v1.html', context)
    else:
        return error_405()

def manage_static_pages(request):
    context = admin_tempresp(request, 'view_static_page')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        is_active = request.GET.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        query_params = {}

        if count_chars(query) != 0:
            query_params['title__icontains'] = query
        else:
            query = ''
        
        if is_active:
            query_params['is_active'] = True

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_static_pages = Static_Pages.objects.all().count()
        no_of_pages = math.ceil(no_of_static_pages/items_per_page)     
        if no_of_static_pages != 0 and page > no_of_pages:
            return error_404()
        if no_of_static_pages != 0:
            static_pages_db = Static_Pages.objects.filter(**query_params).values('id', 'title', 'slug', 'image', 'is_active', 'timestamp').order_by('-last_updated').order_by('-timestamp')[(page-1)*items_per_page:page*items_per_page]
        else:
            static_pages_db = []
        for static_page_db in static_pages_db:
            if static_page_db['image']:
                static_page_db['image'] = MEDIA_URL+static_page_db['image']
        context.update({'pages':static_pages_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/static-pages/manage-static-pages-v1.html', context)
    else:
        return error_405()

def check_edit_static_page_frm(title, slug, image, content):
    resp = {'correct':False, 'optional_fields':{}}
    if static_page_frm_vldn.validate_title(title) == 'success' and\
    static_page_frm_vldn.validate_slug(slug) == 'success' and\
    static_page_frm_vldn.validate_content(content) == 'success':
        resp['correct'] = True
        resp['optional_fields'].update({
            'image':validate_image(image)
        })
    return resp

def add_static_page(request):
    context = admin_tempresp(request, 'add_static_page')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['page'] = {'is_active':True}
        return render(request, 'admin/static-pages/add-static-page-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        slug = request.POST.get('slug', '')
        try:
            img = request.FILES['image']
        except:
            img = None
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False

        content = request.POST.get('content', '')
        
        frm_vr = check_edit_static_page_frm(
            title=title,
            slug=slug,
            image=img,
            content=content
        )
        if frm_vr['correct']:
            if frm_vr['optional_fields']['image'] != 'success':
                img = None

            if Static_Pages.objects.filter(title=title).exists():
                messages.add_message(request, messages.ERROR, 'This title already exists.')
                context.update({'page':{'title':title, 'slug':slug, 'is_active':is_active, 'content':content}})
                return render(request, 'admin/static-pages/add-static-page-v1.html', context)
            
            elif Static_Pages.objects.filter(slug=slug).exists():
                messages.add_message(request, messages.ERROR, 'This slug already exists.')
                context.update({'page':{'title':title, 'slug':slug, 'is_active':is_active, 'content':content}})
                return render(request, 'admin/static-pages/add-static-page-v1.html', context)

            Static_Pages.objects.create(
                title=title,
                slug=slug,
                image=img,
                is_active=is_active,
                content=content
            )
            messages.add_message(request, messages.SUCCESS, 'Static page has been added successfully.')
            return redirect('/admin/static-pages/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while adding static page.')
        return redirect('/admin/static-pages/')
    else:
        return error_405()

def edit_static_page(request, id):
    context = admin_tempresp(request, 'edit_static_page')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        static_page_db = Static_Pages.objects.filter(id=id).values('id', 'title', 'slug', 'image', 'is_active', 'content').first()
        if static_page_db:
            if static_page_db['image']:
                static_page_db['image'] = MEDIA_URL+static_page_db['image']

            context['page'] = static_page_db
            return render(request, 'admin/static-pages/edit-static-page-v1.html', context)
        else:
            return error_404()
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        slug = request.POST.get('slug', '')
        try:
            img = request.FILES['image']
        except:
            img = None
        is_active = request.POST.get('is_active', '')
        is_delete_img = request.POST.get('is_delete_image', '')
        if is_delete_img == 'on':
            is_delete_img = True
        else:
            is_delete_img = False
        
        
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        content = request.POST.get('content', '')

        frm_vr = check_edit_static_page_frm(
            title=title,
            slug=slug,
            image=img,
            content=content
        )
        if frm_vr['correct']:
            update_params = {}
            if is_delete_img:
                update_params['image'] = None
            elif img:
                update_params['image'] = img

            if Static_Pages.objects.filter(title=title).exclude(id=id).exists():
                messages.add_message(request, messages.ERROR, 'This title already exists.')
                context.update({'page':{'title':title, 'slug':slug, 'is_active':is_active, 'content':content}})
                return render(request, 'admin/admins/edit-admin-v1.html', context)
            
            elif Static_Pages.objects.filter(slug=slug).exclude(slug=slug).exists():
                messages.add_message(request, messages.ERROR, 'This slug already exists.')
                context.update({'page':{'title':title, 'slug':slug, 'is_active':is_active, 'content':content}})
                return render(request, 'admin/admins/edit-admin-v1.html', context)

            static_page_obj = Static_Pages.objects.filter(id=id).first()
            if static_page_obj:
                static_page_obj.title = title
                static_page_obj.slug = slug
                static_page_obj.content = content
                static_page_obj.is_active = is_active
                static_page_obj.last_updated=localtime()
                try:
                    static_page_obj.image = update_params['image']
                except: pass
                static_page_obj.save()
            messages.add_message(request, messages.SUCCESS, 'Static page has been updated successfully.')
            return redirect('/admin/static-pages/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating static page.')
        return redirect('/admin/static-pages/')
    else:
        return error_405()

def preview_static_page(request, id):
    if request.method == 'GET':
        context = {**tempresp(), **admin_tempresp(request, 'view_static_page')}
        page_db = Static_Pages.objects.filter(id=id).values('id', 'title', 'slug', 'image', 'is_active', 'content').first()
        if page_db:
            if page_db['image']:
                page_db['image'] = MEDIA_URL+page_db['image']
            context['page'] = page_db
            context['admin_preview'] = True
            return render(request, 'static-page/static-page-v1.html', context)
        else:
            return error_404()
    else:
        return error_404()

def manage_gallary(request):
    context = admin_tempresp(request, 'view_gallary')
    context['groups'] = Gallary_Groups.objects.filter().values('id', 'title', 'is_active')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        group = request.GET.get('group', '')
        is_active = request.GET.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        is_grp_active = request.GET.get('is_group_active', '')
        if is_grp_active == 'on':
            is_grp_active = True
        else:
            is_grp_active = False
        query_params = {}

        if count_chars(query) != 0:
            query_params['title__icontains'] = query
        else:
            query = ''
        
        if validate_id(group) == 'success':
            group = int(group)
            query_params['group__id'] = group
        else:
            group = ''
        
        if is_active:
            query_params['is_active'] = True
        
        if is_grp_active:
            query_params['group__is_active'] = True
        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_files = Gallary.objects.all().count()
        no_of_pages = math.ceil(no_of_files/items_per_page)     
        if no_of_files != 0 and page > no_of_pages:
            return error_404()
        if no_of_files != 0:
            files_db = Gallary.objects.filter(**query_params).values('id', 'type', 'title', 'file', 'group__id', 'group__title', 'group__only_for', 'group__is_active', 'is_active', 'timestamp').order_by('-last_updated', '-group__last_updated')[(page-1)*items_per_page:page*items_per_page]
        else:
            files_db = []
        for file_db in files_db:
            file_db['group__only_for'] = ', '.join(map(lambda x: x.capitalize(), file_db['group__only_for']))
            file_db['file'] = MEDIA_URL+file_db['file']
        context.update({'files':files_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'group':group, 'is_active':is_active, 'is_group_active':is_grp_active, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/gallary/manage-gallary-v1.html', context)
    else:
        return error_405()

def check_add_gallary_file_frm(title, group, file):
    resp = {'correct':False}
    file_vr = validate_file(file)
    if gallary_file_frm_vldn.validate_title(title) == 'success' and validate_id(group) == 'success' and\
    file_vr['status'] == 'success':
        resp['correct'] = True
        resp['file_type'] = file_vr['type']
    return resp

def add_gallary_file(request):
    context = admin_tempresp(request, 'add_gallary_file')
    context['groups'] = Gallary_Groups.objects.filter().values('id', 'title', 'is_active')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['file'] = {'is_active':True}
        return render(request, 'admin/gallary/add-gallary-file-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        group = request.POST.get('group', '')
        try:
            file = request.FILES['file']
        except:
            file = None
        
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        frm_vr = check_add_gallary_file_frm(
            title=title,
            group=group,
            file=file
        )
        if frm_vr['correct']:
            if Gallary.objects.filter(title=title).exists():
                messages.add_message(request, messages.ERROR, 'This title already exists.')
                context['file'] = {'title':title, 'group':int(group), 'is_active':is_active}
                return render(request, 'admin/gallary/add-gallary-file-v1.html', context)

            Gallary.objects.create(
                title=title,
                group_id=group,
                type=frm_vr['file_type'],
                file=file,
                is_active=is_active
            )
            messages.add_message(request, messages.SUCCESS, 'Gallary file has been added successfully.')
            return redirect('/admin/gallary/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while adding gallary file.')
        return redirect('/admin/gallary/')
    else:
        return error_405()

def check_edit_gallary_file_frm(title, group, file):
    resp = {'correct':False, 'fields':{}}
    if gallary_file_frm_vldn.validate_title(title) == 'success' and validate_id(group) == 'success':
        resp['correct'] = True
        resp['fields'].update({
            'file':validate_file(file)
        })
    return resp

def edit_gallary_file(request, id):
    context = admin_tempresp(request, 'edit_gallary_file')
    context['groups'] = Gallary_Groups.objects.filter().values('id', 'title', 'is_active')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        file_db = Gallary.objects.filter(id=id).values('id', 'title', 'group', 'file', 'is_active').first()
        if file_db:
            file_db['file'] = MEDIA_URL+file_db['file']
            context['file'] = file_db
            return render(request, 'admin/gallary/edit-gallary-file-v1.html', context)
        else:
            return error_404()
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        group = request.POST.get('group', '')
        try:
            file = request.FILES['file']
        except:
            file = None
        
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        frm_vr = check_edit_gallary_file_frm(
            title=title,
            group=group,
            file=file
        )
        if frm_vr['correct']:
            update_params = {}
            if frm_vr['fields']['file']['status'] == 'success':
                update_params.update({
                    'file':file,
                    'type':frm_vr['fields']['file']['type']
                })

            if Gallary.objects.filter(title=title).exclude(id=id).exists():
                messages.add_message(request, messages.ERROR, 'This title already exists.')
                context['file'] = {'title':title, 'group':int(group), 'is_active':is_active}
                return render(request, 'admin/gallary/edit-gallary-file-v1.html', context)

            gallary_file_obj = Gallary.objects.filter(id=id).first()
            if  gallary_file_obj:
                gallary_file_obj.title = title
                gallary_file_obj.group_id = group
                gallary_file_obj.is_active = is_active
                gallary_file_obj.last_updated=localtime()
                if len(update_params) != 0:
                    if update_params.get('file', None):
                        gallary_file_obj.file = file
                    
                    if update_params.get('type', None):
                        gallary_file_obj.type = update_params['type']
                
                gallary_file_obj.save()
            
            messages.add_message(request, messages.SUCCESS, 'Gallary file has been updated successfully.')
            return redirect('/admin/gallary/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating gallary file.')
        return redirect('/admin/gallary/')
    else:
        return error_405()

def preview_gallary_file(request, id):
    if request.method == 'GET':
        context = admin_tempresp(request, 'preview_gallary_file')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        file_db = Gallary.objects.filter(id=id).values('id', 'title', 'type', 'file', 'is_active', 'group__id', 'group__title', 'group__is_active', 'group__only_for', 'last_updated', 'timestamp').first()
        if file_db:
            file_db['group__only_for'] = ', '.join(map(lambda x: x.capitalize(), file_db['group__only_for']))
            file_db['file'] = MEDIA_URL+file_db['file']
            context['file'] = file_db
            return render(request, 'admin/gallary/preview-gallary-file-v1.html', context)
        else:
            return error_404()
    else:
        return error_405()

def manage_gallary_groups(request):
    context = admin_tempresp(request, 'view_gallary_group')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        is_active = request.GET.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        query_params = {}

        if count_chars(query) != 0:
            query_params['title__icontains'] = query
        else:
            query = ''
        
        if is_active:
            query_params['is_active'] = True

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_grps = Gallary_Groups.objects.all().count()
        no_of_pages = math.ceil(no_of_grps/items_per_page)     
        if no_of_grps != 0 and page > no_of_pages:
            return error_404()
        if no_of_grps != 0:
            grps_db = Gallary_Groups.objects.filter(**query_params).values('id', 'title', 'only_for', 'is_active', 'timestamp').order_by('-last_updated')[(page-1)*items_per_page:page*items_per_page]
        else:
            grps_db = []
        for grp_db in grps_db:
            grp_db['only_for'] = ', '.join(map(lambda x: x.capitalize(), grp_db['only_for']))
        context.update({'groups':grps_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'is_active':is_active, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/gallary-groups/manage-gallary-groups-v1.html', context)
    else:
        return error_405()

def check_edit_gallary_group_frm(title, only_for):
    resp = {'correct':False}
    if gallary_group_frm_vldn.validate_title(title) == 'success' and\
    gallary_group_frm_vldn.validate_only_for(only_for) == 'success':
        resp['correct'] = True
    return resp

def add_gallary_group(request):
    context = admin_tempresp(request, 'add_gallary_group')
    context['gallary_types'] = gallary_types
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['group'] = {'is_active':True}
        return render(request, 'admin/gallary-groups/add-gallary-group-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        is_active = request.POST.get('is_active', '')
        
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        
        try:
            only_for = json.loads(request.POST.get('only_for', ''))
        except:
            only_for = []
        
        frm_vr = check_edit_gallary_group_frm(
            title=title,
            only_for=only_for
        )
        if frm_vr['correct']:
                if Gallary_Groups.objects.filter(title=title).exists():
                    messages.add_message(request, messages.ERROR, 'This title already exists.')
                    context['group'] = {'title':title, 'only_for':only_for, 'is_active':is_active}
                    return render(request, 'admin/gallary-groups/add-gallary-group-v1.html', context)

                Gallary_Groups.objects.create(
                    title=title,
                    only_for=only_for,
                    is_active=is_active
                )
                messages.add_message(request, messages.SUCCESS, 'Gallary group has been added successfully.')
                return redirect('/admin/gallary-groups/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while adding gallary group.')
        return redirect('/admin/gallary-groups/')
    else:
        return error_405()

def edit_gallary_group(request, id):
    context = admin_tempresp(request, 'edit_gallary_group')
    context['gallary_types'] = gallary_types
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        group_db = Gallary_Groups.objects.filter(id=id).values('id', 'title', 'only_for', 'is_active').first()
        if group_db:
            context['group'] = group_db
            return render(request, 'admin/gallary-groups/edit-gallary-group-v1.html', context)
        else:
            return error_404()
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        is_active = request.POST.get('is_active', '')
        
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        
        try:
            only_for = json.loads(request.POST.get('only_for', ''))
        except:
            only_for = []
        
        frm_vr = check_edit_gallary_group_frm(
            title=title,
            only_for=only_for
        )
        if frm_vr['correct']:
                if Gallary_Groups.objects.filter(title=title).exclude(id=id).exists():
                    messages.add_message(request, messages.ERROR, 'This title already exists.')
                    context['group'] = {'title':title, 'only_for':only_for, 'is_active':is_active}
                    return render(request, 'admin/gallary-groups/edit-gallary-group-v1.html', context)

                Gallary_Groups.objects.filter(id=id).update(
                    title=title,
                    only_for=only_for,
                    is_active=is_active,
                    last_updated=localtime()
                )
                messages.add_message(request, messages.SUCCESS, 'Gallary group has been updated successfully.')
                return redirect('/admin/gallary-groups/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating gallary group.')
        return redirect('/admin/gallary-groups/')
    else:
        return error_405()

def preview_gallary_group(request, id):
    if request.method == 'GET':
        context = admin_tempresp(request, 'preview_gallary_group')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        grp_db = Gallary_Groups.objects.filter(id=id).values('id', 'title', 'only_for', 'is_active', 'last_updated', 'timestamp')
        if grp_db:
            for grp_db in grp_db:
                grp_db['only_for'] = ', '.join(map(lambda x: gallary_types[x], grp_db['only_for']))
        else:
            return error_404()
        context.update({'group':grp_db})
        return render(request, 'admin/gallary-groups/preview-gallary-group-v1.html', context)
    else:
        return error_405()

def manage_notices(request):
    if request.method == 'GET':
        context = admin_tempresp(request, 'view_notice')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        query_params = {}

        if count_chars(query) != 0:
            query_params['title__icontains'] = query
        else:
            query = ''

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_notices = Notices.objects.all().count()
        no_of_pages = math.ceil(no_of_notices/items_per_page)     
        if no_of_notices != 0 and page > no_of_pages:
            return error_404()
        if no_of_notices != 0:
            notices_db = Notices.objects.filter(**query_params).values('id', 'title', 'attachment', 'timestamp').order_by('-timestamp')[(page-1)*items_per_page:page*items_per_page]
        else:
            notices_db = []
        for notice_db in notices_db:
            if notice_db['attachment']:
                notice_db['attachment'] = MEDIA_URL+notice_db['attachment']
        context.update({'notices':notices_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/notices/manage-notices-v1.html', context)
    else:
        return error_405()

def check_edit_notice_frm(title, content):
    resp = {'correct':False}
    if notice_frm_vldn.validate_title(title) == 'success' and notice_frm_vldn.validate_content(content) == 'success':
        resp['correct'] = True
    return resp
        
def add_notice(request):
    context = admin_tempresp(request, 'add_notice')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        return render(request, 'admin/notices/add-notice-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        content = remove_extraspaces(request.POST.get('content', ''))
        try:
            attachment = request.FILES['attachment']
        except:
            attachment = None
        
        frm_vr = check_edit_notice_frm(
            title=title,
            content=content
        )
        if frm_vr['correct']:
                Notices.objects.create(
                    title=title,
                    content=content,
                    attachment=attachment
                )
                messages.add_message(request, messages.SUCCESS, 'Notice has been added successfully.')
                return redirect('/admin/notices/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while adding notice.')
        return redirect('/admin/notices/')
    else:
        return error_405()

def edit_notice(request, id):
    context = admin_tempresp(request, 'edit_notice')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        notice_db = Notices.objects.filter(id=id).values('id', 'title', 'content', 'attachment').first()
        if notice_db:
            if notice_db['attachment']:
                notice_db['attachment'] = MEDIA_URL+notice_db['attachment']

            context['notice'] = notice_db
            return render(request, 'admin/notices/edit-notice-v1.html', context)
        else:
            return error_404()
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        content = remove_extraspaces(request.POST.get('content', ''))
        try:
            attachment = request.FILES['attachment']
        except:
            attachment = None
        is_delete_attachment = request.POST.get('is_delete_attachment', '')
        if is_delete_attachment == 'on':
            is_delete_attachment = True
        else:
            is_delete_attachment = False

        frm_vr = check_edit_notice_frm(
            title=title,
            content=content
        )
        if frm_vr['correct']:
            update_params = {}
            if is_delete_attachment:
                update_params['attachment'] = None
            elif attachment:
                update_params['attachment'] = attachment

            notice_obj = Notices.objects.filter(id=id).first()
            if notice_obj:
                notice_obj.title = title
                notice_obj.content = content
                notice_obj.last_updated=localtime()
                try:
                    notice_obj.attachment = update_params['attachment']    
                except: pass
                notice_obj.save()
            messages.add_message(request, messages.SUCCESS, 'Notice has been updated successfully.')
            return redirect('/admin/notices/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating notice.')
        return redirect('/admin/notices/')
    else:
        return error_405()

def preview_notice(request, id):
    if request.method == 'GET':
        context = admin_tempresp(request, 'preview_notice')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        notice_db = Notices.objects.filter(id=id).values('id', 'title', 'content', 'last_updated', 'timestamp').first()
        if notice_db:
            context['notice'] = notice_db
            return render(request, 'admin/notices/preview-notice-v1.html', context)
        else:
            return error_404()
    else:
        return error_405()

def manage_admins(request):
    if request.method == 'GET':
        context = admin_tempresp(request, 'superadmin')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        is_active = request.GET.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        is_superadmin = request.GET.get('is_superadmin', '')
        if is_superadmin == 'on':
            is_superadmin = True
        else:
            is_superadmin = False
        query_params = {}

        if admin_frm_vldn.validate_phone(query) == 'success':
            query_params['phone__icontains'] = query
        
        if is_active:
            query_params['is_active'] = True
        
        if is_superadmin:
            query_params['is_superadmin'] = True

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_admins = Admins.objects.all().count()
        no_of_pages = math.ceil(no_of_admins/items_per_page)            
        if no_of_admins > 0 and page > no_of_pages:
            return error_404()
        if no_of_admins != 0:
            admins_db = Admins.objects.filter(**query_params).values('id', 'name', 'phone', 'email', 'is_active', 'is_superadmin', 'city', 'state').order_by('-last_updated')[(page-1)*items_per_page:page*items_per_page]
        else:
            admins_db = []
        
        for admin_db in admins_db:
            address = []
            if admin_db['city']:
                address.append(admin_db['city'])
            if admin_db['state']:
                address.append(admin_db['state'])
            address.append('India')
            admin_db['address'] = ', '.join(address)
        context.update({'admins':admins_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'is_active':is_active, 'is_superadmin':is_superadmin, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/admins/manage-admins-v1.html', context)
    else:
        return error_405()

def check_add_admin_form(name, username, password, phone, email, is_active, is_superadmin, permissions, city, state):
    resp = {'correct':False, 'optional_fields':{}}
    if admin_frm_vldn.validate_name(name) == 'success' and admin_frm_vldn.validate_username(username) == 'success' and\
    admin_frm_vldn.validate_password(password) == 'success' == 'success' and admin_frm_vldn.validate_phone(phone) == 'success' and\
    validate_boolean(is_active) == 'success' and validate_boolean(is_superadmin) == 'success' and type(permissions) == list:
        resp['correct'] = True
        resp['optional_fields'].update({
            'email':admin_frm_vldn.validate_email(email),
            'city':admin_frm_vldn.validate_city(city),
            'state':admin_frm_vldn.validate_state(state)
        })
    return resp

def add_admin(request):
    context = admin_tempresp(request, 'superadmin')
    with open(indian_states_path) as fp:
        context.update({'states':json.load(fp), 'all_permissions':admin_permissions})
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['admin'] = {'is_active':True}
        return render(request, 'admin/admins/add-admin-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        name = remove_extraspaces(request.POST.get('name', ''))
        username = remove_extraspaces(request.POST.get('username', ''))
        password = request.POST.get('password', '')
        phone = request.POST.get('phone', '')
        email = remove_extraspaces(request.POST.get('email', '')).lower()
        
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        
        is_superadmin = request.POST.get('is_superadmin', '')
        if is_superadmin == 'on':
            is_superadmin = True
        else:
            is_superadmin = False
        
        try:
            permissions = json.loads(request.POST.get('permissions', ''))
        except:
            permissions = []
        
        city = remove_extraspaces(request.POST.get('city', ''))
        state = request.POST.get('state', '')

        frm_vr = check_add_admin_form(
            name=name,
            username=username,
            password=password,
            phone=phone, 
            email=email,
            is_active=is_active, 
            is_superadmin=is_superadmin,
            permissions=permissions,
            city=city,
            state=state
        )
        if frm_vr['correct']:
            if frm_vr['optional_fields']['email'] != 'success':
                email = None
            
            if frm_vr['optional_fields']['city'] != 'success':
                city = None
            
            if frm_vr['optional_fields']['state'] != 'success':
                state = None
            
            with open(admin_dtls_path, 'r') as fp:
                file_user = json.load(fp)

            if file_user['username'].lower() == username.lower():
                messages.add_message(request, messages.ERROR, 'This username is reserved, choose another one.')
                context['admin'] = {'name':name, 'username':username, 'phone':phone, 'email':email, 'is_active':is_active, 'is_superadmin':is_superadmin, 'permissions':permissions, 'city':city, 'state':state}
                return render(request, 'admin/admins/add-admin-v1.html', context)
            
            elif Admins.objects.filter(phone=phone).exists():
                messages.add_message(request, messages.ERROR, 'This mobile number already exists.')
                context['admin'] = {'name':name, 'username':username, 'phone':phone, 'email':email, 'is_active':is_active, 'is_superadmin':is_superadmin, 'permissions':permissions, 'city':city, 'state':state}
                return render(request, 'admin/admins/add-admin-v1.html', context)
            
            elif Admins.objects.filter(username=username).exists():
                messages.add_message(request, messages.ERROR, 'This username already exists.')
                context['admin'] = {'name':name, 'username':username, 'phone':phone, 'email':email, 'is_active':is_active, 'is_superadmin':is_superadmin, 'permissions':permissions, 'city':city, 'state':state}
                return render(request, 'admin/admins/add-admin-v1.html', context)
            
            else:
                if len(permissions) == 0:
                    permissions = None
                
                Admins.objects.create(
                    name=name,
                    username=username.lower(),
                    password=password_maker_checker(password).make_password(),
                    phone=phone,
                    email=email,
                    is_active=is_active,
                    is_superadmin=is_superadmin,
                    permissions=permissions,
                    city=city,
                    state=state
                )
                messages.add_message(request, messages.SUCCESS, 'New admin has been added successfully.')
                return redirect('/admin/admins/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while adding admin.')
        return redirect('/admin/admins/')
    else:
        return error_405()

def check_edit_admin_form(name, username, phone, email, is_active, is_superadmin, permissions, city, state):
    resp = {'correct':False, 'optional_fields':{}}
    if admin_frm_vldn.validate_name(name) == 'success' and admin_frm_vldn.validate_username(username) == 'success' and\
    admin_frm_vldn.validate_phone(phone) == 'success' and validate_boolean(is_active) == 'success' and\
    validate_boolean(is_superadmin) == 'success' and type(permissions) == list:
        resp['correct'] = True
        resp['optional_fields'].update({
            'email':admin_frm_vldn.validate_email(email),
            'city':admin_frm_vldn.validate_city(city),
            'state':admin_frm_vldn.validate_state(state)
        })
    return resp

def edit_admin(request, id):
    context = admin_tempresp(request, 'superadmin')
    with open(indian_states_path) as fp:
        context.update({'states':json.load(fp), 'all_permissions':admin_permissions})
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        admin_db = Admins.objects.filter(id=id).values('id', 'name', 'username', 'phone', 'email', 'is_active', 'is_superadmin', 'permissions', 'city', 'state', 'timestamp').first()
        if admin_db:
            if not admin_db['email']:
                admin_db['email'] = ''

            if not admin_db['city']:
                admin_db['city'] = ''

            if not admin_db['state']:
                admin_db['state'] = ''

            context['admin'] = admin_db
            return render(request, 'admin/admins/edit-admin-v1.html', context)
        else:
            return error_404()
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        name = remove_extraspaces(request.POST.get('name', ''))
        username = remove_extraspaces(request.POST.get('username', ''))
        phone = request.POST.get('phone', '')
        email = remove_extraspaces(request.POST.get('email', '')).lower()
        
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        
        is_superadmin = request.POST.get('is_superadmin', '')
        if is_superadmin == 'on':
            is_superadmin = True
        else:
            is_superadmin = False
        
        try:
            permissions = json.loads(request.POST.get('permissions', ''))
        except:
            permissions = []
        
        city = remove_extraspaces(request.POST.get('city', ''))
        state = request.POST.get('state', '')

        frm_vr = check_edit_admin_form(
            name=name,
            username=username,
            phone=phone, 
            email=email,
            is_active=is_active, 
            is_superadmin=is_superadmin,
            permissions=permissions,
            city=city,
            state=state,
        )
        if frm_vr['correct']:
            if frm_vr['optional_fields']['email'] != 'success':
                email = None
            
            if frm_vr['optional_fields']['city'] != 'success':
                city = None
            
            if frm_vr['optional_fields']['state'] != 'success':
                state = None

            with open(admin_dtls_path, 'r') as fp:
                file_user = json.load(fp)

            if file_user['username'].lower() == username.lower():
                messages.add_message(request, messages.ERROR, 'This username is reserved, choose another one.')
                context.update({'name':name, 'username':username, 'phone':phone, 'email':email, 'is_active':is_active, 'is_superadmin':is_superadmin, 'permissions':permissions, 'city':city, 'state':state})
                return render(request, 'admin/admins/add-admin-v1.html', context)
            
            elif Admins.objects.filter(phone=phone).exclude(id=id).exists():
                messages.add_message(request, messages.ERROR, 'This mobile number already exists.')
                context.update({'name':name, 'username':username, 'phone':phone, 'email':email, 'is_active':is_active, 'is_superadmin':is_superadmin, 'permissions':permissions, 'city':city, 'state':state})
                return render(request, 'admin/admins/add-admin-v1.html', context)
            
            elif Admins.objects.filter(username=username).exclude(id=id).exists():
                messages.add_message(request, messages.ERROR, 'This username already exists.')
                context.update({'name':name, 'username':username, 'phone':phone, 'email':email, 'is_active':is_active, 'is_superadmin':is_superadmin, 'permissions':permissions, 'city':city, 'state':state})
                return render(request, 'admin/admins/edit-admin-v1.html', context)
            
            else:
                if len(permissions) == 0:
                    permissions = None
                
                Admins.objects.filter(id=id).update(
                    name=name,
                    username=username.lower(),
                    phone=phone,
                    email=email,
                    is_active=is_active,
                    is_superadmin=is_superadmin,
                    permissions=permissions,
                    city=city,
                    state=state,
                    last_updated=localtime()
                )
                if not is_active:
                    sessions_db = Admins_Sessions.objects.filter(admin__id=id).values('session__session_key')
                    for session_db in sessions_db:
                        SessionStore(session_db['session__session_key']).delete()
                else:
                    if not permissions:
                        permissions = []
                    if is_superadmin:
                        permissions.append('superadmin')
                    update_admin_login_session(
                        admin_id=id,
                        username=username.lower(),
                        name=name,
                        phone=phone,
                        permissions=permissions
                    )
                messages.add_message(request, messages.SUCCESS, 'Admin profile has been updated successfully.')
                return redirect('/admin/admins/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating admin profile.')
        return redirect('/admin/admins/')
    else:
        return error_405()

def change_password_admin(request, id):
    context = admin_tempresp(request, 'superadmin')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['admin_id'] = id
        return render(request, 'admin/admins/change-password-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        new_password = request.POST.get('new_password')
        if admin_frm_vldn.validate_password(new_password) == 'success':
            Admins.objects.filter(id=id).update(
                password=password_maker_checker(new_password).make_password(),
                last_updated=localtime()
            )
            messages.add_message(request, messages.SUCCESS, 'Admin password has been changed successfully.')
            return redirect('/admin/admins/')
        messages.add_message(request, messages.ERROR, 'There was some error occured while changing admin password.')
        return redirect('/admin/admins/')
    else:
        return error_405()

def preview_admin(request, id):
    if request.method == 'GET':
        context = admin_tempresp(request, 'superadmin')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        admin_db = Admins.objects.filter(id=id).values('id', 'name', 'username', 'phone', 'email', 'is_active', 'is_superadmin', 'permissions', 'city', 'state', 'last_updated', 'timestamp').first()
        if not admin_db:
            return error_404()
        else:
            if not admin_db['email']:
                admin_db['email'] = 'NA'

            if not admin_db['permissions']:
                admin_db['permissions'] = 'NA'
            else:
                permissions = ''
                for i in admin_db['permissions']:
                    if permissions != '':
                        permissions += ', '+admin_permissions[i]
                    else:
                        permissions += admin_permissions[i]
                admin_db['permissions'] = permissions

            address = []
            if admin_db['city']:
                address.append(admin_db['city'])
            if admin_db['state']:
                address.append(admin_db['state'])
            address.append('India')
            admin_db['address'] = ', '.join(address)
        context['admin'] = admin_db
        return render(request, 'admin/admins/preview-admin-v1.html', context)
    else:
        return error_405()

def manage_admin_sessions(request, id):
    if request.method == 'GET':
        context = admin_tempresp(request, 'superadmin')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_sessions = Admins_Sessions.objects.all().count()
        no_of_pages = math.ceil(no_of_sessions/items_per_page)
        if no_of_sessions > 0 and page > no_of_pages:
            return error_404()
        if no_of_sessions != 0:
            sessions_db = Admins_Sessions.objects.filter(admin__id=id).values('id', 'ip', 'device_family', 'device_type', 'os_family', 'browser_family', 'browser_version', 'timestamp').order_by('-timestamp')[(page-1)*items_per_page:page*items_per_page]
        else:
            sessions_db = []

        context.update({'sessions':sessions_db, 'page':page, 'no_of_pages':no_of_pages, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/admins/sessions/manage-sessions-v1.html', context)
    else:
        return error_405()

def manage_home_slides(request):
    if request.method == 'GET':
        context = admin_tempresp(request, 'view_home_slide')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        items_per_page = 10
        page = request.GET.get('page', '1')
        query = request.GET.get('q', '')
        is_active = request.GET.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        query_params = {}

        if count_chars(query) != 0:
            query_params['title__icontains'] = query
        else:
            query = ''
        
        if is_active:
            query_params['is_active'] = True

        if page.isnumeric():
            page = int(page)
        else:
            return error_404()
        
        no_of_slides = Home_Slides.objects.all().count()
        no_of_pages = math.ceil(no_of_slides/items_per_page)     
        if no_of_slides != 0 and page > no_of_pages:
            return error_404()
        if no_of_slides != 0:
            slides_db = Home_Slides.objects.filter(**query_params).values('id', 'title', 'image', 'url', 'target_blank', 'is_active', 'timestamp').order_by('-last_updated')[(page-1)*items_per_page:page*items_per_page]
        else:
            slides_db = []
        for slide_db in slides_db:
            if slide_db['image']:
                slide_db['image'] = MEDIA_URL+slide_db['image']
        context.update({'slides':slides_db, 'page':page, 'no_of_pages':no_of_pages, 'query':query, 'is_active':is_active, 'previous_page':page-1, 'next_page':page+1})
        return render(request, 'admin/home-slides/manage-home-slides-v1.html', context)
    else:
        return error_405()

def check_add_home_slide_frm(title, image, url):
    resp = {'correct':False, 'optional_fields':{}}
    if home_slide_frm_vldn.validate_title(title) == 'success' and\
    validate_image(image) == 'success':
        resp['correct'] = True
        resp['optional_fields'].update({
            'url':home_slide_frm_vldn.validate_url(url)
        })
    return resp

def add_home_slide(request):
    context = admin_tempresp(request, 'add_home_slide')
    context['groups'] = Gallary_Groups.objects.filter().values('id', 'title', 'is_active')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['slide'] = {'is_active':True}
        return render(request, 'admin/home-slides/add-home-slide-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        try:
            img = request.FILES['image']
        except:
            img = None
        url = request.POST.get('url', '')
        target_blank = request.POST.get('target_blank', '')
        if target_blank == 'on':
            target_blank = True
        else:
            target_blank = False
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        frm_vr = check_add_home_slide_frm(
            title=title,
            image=img,
            url=url
        )
        if frm_vr['correct']:
            if Home_Slides.objects.filter(title=title).exists():
                messages.add_message(request, messages.ERROR, 'This title already exists.')
                context['slide'] = {'title':title, 'target_blank':target_blank, 'is_active':is_active}
                return render(request, 'admin/home-slides/add-home-slide-v1.html', context)

            Home_Slides.objects.create(
                title=title,
                image=img,
                url=url,
                target_blank=target_blank,
                is_active=is_active
            )
            messages.add_message(request, messages.SUCCESS, 'Home slide has been added successfully.')
            return redirect('/admin/home-slides/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while adding home slide.')
        return redirect('/admin/home-slides/')
    else:
        return error_405()

def check_edit_home_slide_frm(title, image, url):
    resp = {'correct':False, 'fields':{}}
    if home_slide_frm_vldn.validate_title(title) == 'success':
        resp['correct'] = True
        resp['fields'].update({
            'image':validate_image(image),
            'url':home_slide_frm_vldn.validate_url(url)
        })
    return resp

def edit_home_slide(request, id):
    context = admin_tempresp(request, 'edit_home_slide')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        slide_db = Home_Slides.objects.filter(id=id).values('id', 'title', 'image', 'url', 'target_blank', 'is_active').first()
        if slide_db:
            slide_db['image'] = MEDIA_URL+slide_db['image']
            context['slide'] = slide_db
            return render(request, 'admin/home-slides/edit-home-slide-v1.html', context)
        else:
            return error_404()
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        title = remove_extraspaces(request.POST.get('title', ''))
        try:
            img = request.FILES['image']
        except:
            img = None
        url = request.POST.get('url', '')
        target_blank = request.POST.get('target_blank', '')
        if target_blank == 'on':
            target_blank = True
        else:
            target_blank = False
        is_active = request.POST.get('is_active', '')
        if is_active == 'on':
            is_active = True
        else:
            is_active = False
        frm_vr = check_edit_home_slide_frm(
            title=title,
            image=img,
            url=url
        )
        if frm_vr['correct']:
            update_params = {}
            if frm_vr['fields']['image'] == 'success':
                update_params.update({
                    'image':img
                })

            if Home_Slides.objects.filter(title=title).exclude(id=id).exists():
                messages.add_message(request, messages.ERROR, 'This title already exists.')
                context.update({'slide':{'title':title, 'url':url, 'is_active':is_active}})
                return render(request, 'admin/home-slides/edit-home-slide-v1.html', context)

            slide_obj = Home_Slides.objects.filter(id=id).first()
            if  slide_obj:
                slide_obj.title = title
                slide_obj.url = url
                slide_obj.target_blank = target_blank
                slide_obj.is_active = is_active
                slide_obj.is_active = is_active
                slide_obj.last_updated=localtime()
                if len(update_params) != 0:
                    if update_params.get('image', None):
                        slide_obj.image = img
                slide_obj.save()
            
            messages.add_message(request, messages.SUCCESS, 'Home slide has been updated successfully.')
            return redirect('/admin/home-slides/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating home slide.')
        return redirect('/admin/home-slides/')
    else:
        return error_405()

def check_edit_school_info_frm(timing, phone, email, fax, pay_fees_url, facebook, youtube, instagram, twitter):
    resp = {'correct':False, 'optional_fields':{}}
    if school_info_frm_vldn.validate_timing(timing) == 'success' and\
    school_info_frm_vldn.validate_phone(phone) == 'success' and\
    school_info_frm_vldn.validate_email(email) == 'success' and\
    school_info_frm_vldn.validate_url(pay_fees_url) == 'success':
        resp['correct'] = True
        resp['optional_fields'].update({
            'fax':school_info_frm_vldn.validate_url(fax),
            'fb':school_info_frm_vldn.validate_url(facebook),
            'yt':school_info_frm_vldn.validate_url(youtube),
            'instagram':school_info_frm_vldn.validate_url(instagram),
            'twitter':school_info_frm_vldn.validate_url(twitter)
        })
    return resp

def edit_school_info(request):
    context = admin_tempresp(request, 'edit_school_info')
    if request.method == 'GET':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        with open(school_info_path, 'r') as fp:
            context['info'] = json.load(fp)
            return render(request, 'admin/school-info/edit-school-info-v1.html', context)
    elif request.method == 'POST':
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        timing = request.POST.get('timing', '')
        phone = request.POST.get('phone', '')
        email = request.POST.get('email', '')
        fax = request.POST.get('fax', '')
        pay_fees_url = request.POST.get('pay_fees_url', '')
        fb = request.POST.get('facebook', '')
        yt = request.POST.get('youtube', '')
        instagram = request.POST.get('instagram', '')
        twitter = request.POST.get('twitter', '')

        frm_vr = check_edit_school_info_frm(
            timing=timing,
            phone=phone,
            email=email,
            fax=fax,
            pay_fees_url=pay_fees_url,
            youtube=yt,
            facebook=fb,
            instagram=instagram,
            twitter=twitter
        )
        if frm_vr['correct']:
            if frm_vr['optional_fields']['fax'] != 'success':
                fax = ''
            
            if frm_vr['optional_fields']['fb'] != 'success':
                fb = ''
            
            if frm_vr['optional_fields']['yt'] != 'success':
                yt = ''
            
            if frm_vr['optional_fields']['instagram'] != 'success':
                instagram = ''
            
            if frm_vr['optional_fields']['twitter'] != 'success':
                twitter = ''
            
            with open(school_info_path, 'w') as fp:
                info = {
                    'timing':timing,
                    'phone':phone,
                    'fax':fax,
                    'email':email,
                    'facebook':fb,
                    'youtube':yt,
                    'instagram':instagram,
                    'twitter':twitter,
                    'pay_fees_url':pay_fees_url
                }
                json.dump(info, fp)
                messages.add_message(request, messages.SUCCESS, 'School Info has been updated successfully.')
                return redirect('/admin/school-info/')
        
        messages.add_message(request, messages.ERROR, 'There was some error occured while updating school info.')
        return redirect('/admin/school-info/')
    else:
        return error_405()

def pages_views(request):
    if request.method == 'GET':
        context = admin_tempresp(request, 'superadmin')
        if not context['login_profile']['loggedin']:
            return redirect_admin_login(request.get_full_path())
        if not context['login_profile']['permitted']:
            return admin_error_403(request, context)
        context['views'] = {}
        views_upto = 30
        fetch_date = localtime()-timedelta(days=views_upto-1)

        context['views']['home'] = Pages_Views.objects.filter(
            type='home',
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()
        
        context['views']['static_pages'] = Pages_Views.objects.filter(
            type='static',
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()
        
        context['views']['gallary'] = Pages_Views.objects.filter(
            Q(type='photo_gallary') | Q(type='video_gallary') | Q(type='media_gallary'),
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()
        
        context['views']['admission_enquiry'] = Pages_Views.objects.filter(
            type='admission_enquiry',
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()
        
        context['views']['contact'] = Pages_Views.objects.filter(
            type='contact',
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()
        
        context['views']['notices'] = Pages_Views.objects.filter(
            type='notices',
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()
        
        context['views']['notice'] = Pages_Views.objects.filter(
            type='notice',
            timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC)
        ).count()

        return render(request, 'admin/pages-views/pages-views-v1.html', context)
    else:
        return error_405()

def page_views(request, page_type):
    if request.method == 'GET':
        if page_type in ['home', 'static', 'gallary', 'admission_enquiry', 'contact', 'notices']:
            context = admin_tempresp(request, 'superadmin')
            if not context['login_profile']['loggedin']:
                return redirect_admin_login(request.get_full_path())
            if not context['login_profile']['permitted']:
                return admin_error_403(request, context)
            
            views_upto = 30
            today_date = localtime()
            days_list = list(range(0, views_upto))
            context['chart'] = {'days':days_list, 'data':[]}
            for i in days_list:
                fetch_date = today_date-timedelta(days=i)
                fetch_date_after = today_date-timedelta(days=i-1)
                gallary_query_params = []
                general_query_params = {}
                if page_type == 'gallary':
                    gallary_query_params.append(Q(type='photo_gallary') | Q(type='video_gallary') | Q(type='media_gallary'))
                else:
                    general_query_params['type'] = page_type
                    
                context['chart']['data'].append(
                Pages_Views.objects.filter(
                    *gallary_query_params,
                    **general_query_params,
                    timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC),
                    timestamp__lt=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC)
                ).count())
            if page_type == 'static':
                context['chart']['title'] = 'Total Static Pages Views'
            else:
                context['chart']['title'] = str(page_type).capitalize()+' Views'
            return render(request, 'admin/pages-views/page-views-v1.html', context)
        else:
            return error_404()
    else:
        return error_405()

def static_page_views(request, id):    
    if request.method == 'GET':
        if validate_id(id)  == 'success':
            context = admin_tempresp(request, 'superadmin')
            if not context['login_profile']['loggedin']:
                return redirect_admin_login(request.get_full_path())
            if not context['login_profile']['permitted']:
                return admin_error_403(request, context)
            
            views_upto = 30
            today_date = localtime()
            days_list = list(range(0, views_upto))
            context['chart'] = {'days':days_list, 'data':[]}
            for i in days_list:
                fetch_date = today_date-timedelta(days=i)
                fetch_date_after = today_date-timedelta(days=i-1)
                context['chart']['data'].append(
                Pages_Views.objects.filter(
                    type='static',
                    static_page__id=id,
                    timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC),
                    timestamp__lt=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC)
                ).count())
            context['chart']['title'] = 'Static Page Views'
            return render(request, 'admin/pages-views/page-views-v1.html', context)
        else:
            return error_404()
    else:
        return error_405()

def notice_views(request, id):    
    if request.method == 'GET':
        if validate_id(id)  == 'success':
            context = admin_tempresp(request, 'superadmin')
            if not context['login_profile']['loggedin']:
                return redirect_admin_login(request.get_full_path())
            if not context['login_profile']['permitted']:
                return admin_error_403(request, context)
            
            views_upto = 30
            today_date = localtime()
            days_list = list(range(0, views_upto))
            context['chart'] = {'days':days_list, 'data':[]}
            for i in days_list:
                fetch_date = today_date-timedelta(days=i)
                fetch_date_after = today_date-timedelta(days=i-1)
                context['chart']['data'].append(
                Pages_Views.objects.filter(
                    type='notice',
                    notice__id=id,
                    timestamp__gte=datetime(year=fetch_date.year, month=fetch_date.month, day=fetch_date.day, tzinfo=pytz.UTC),
                    timestamp__lt=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC)
                ).count())
            context['chart']['title'] = 'Notice Views'
            return render(request, 'admin/pages-views/page-views-v1.html', context)
        else:
            return error_404()
    else:
        return error_405()