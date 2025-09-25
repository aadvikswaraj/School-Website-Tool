from datetime import datetime, timedelta
from email.utils import localtime
from django.contrib.sessions.backends.db import SessionStore
from django.http import JsonResponse
import pytz
from bdps.errors import api_error_405
from core.models import Admins, Admins_Sessions, Admission_Enquiries, Contacts, Gallary, Gallary_Groups, Home_Slides, Notices, Pages_Views, Static_Pages
from frm_vldn.basic_frm_vldn import validate_id, validate_number
from frm_vldn.check_inp import json_frm

def check_admin_loggedin(request):
    '''
    This Field Returns User is Loggedin or Not with admin_id, name, phone, email and found in boolean
    '''
    resp = {'session':None}
    session_details = None
    try:
        session_details = request.session['admin_profile']
    except:
        pass
    if session_details != None:
        try:
            resp.update({
                'admin_id':session_details['admin_id'],
                'username':session_details['username'],
                'name': session_details['name'],
                'phone': session_details['phone'],
                'permissions': session_details['permissions'],
                'found': True,
                'session':session_details
            })
        except:
            resp['found'] = False
    else:
        resp['found'] = False
    return resp

def admin_api_resp(request, permission:str=None, loggedin:bool=True):
    if loggedin:
        resp = {'success':False, 'loggedin':False, 'permitted':True, 'data':{}, 'error':False, 'session':None}
        loggedin_resp = check_admin_loggedin(request)
        if loggedin_resp['found']:
            resp['loggedin'] = True
            resp['session'] = loggedin_resp['session']  
            if permission and permission not in loggedin_resp['permissions'] and 'superadmin' not in loggedin_resp['permissions']:
                resp['permitted'] = False
        return resp
    else:
        return {'success':False, 'data':{}, 'error':False}

def update_admin_login_session(admin_id, username, name, phone, permissions):
    session_details = {'admin_id':admin_id, 'username':username, 'name':name, 'phone':phone, 'permissions':permissions}
    if admin_id == 'root':
        session_keys_db = Admins_Sessions.objects.filter(is_root=True).values('session__session_key')
    else:
        session_keys_db = Admins_Sessions.objects.filter(admin__id=session_details['admin_id']).values('session__session_key')
        
    for session_key_db in session_keys_db:
        session_obj = SessionStore(session_key=session_key_db['session__session_key'])
        session_obj['admin_profile'] = session_details
        session_obj.save()

def set_admin_login_session(request, admin_id, username, name, phone, permissions):
    session_details = {'admin_id':admin_id, 'username':username, 'name':name, 'phone':phone, 'permissions':permissions}
    request.session.create()
    session = request.session
    session['admin_profile'] = session_details
    try:
        device_family = request.user_agent.device.family
    except:
        device_family = None
    try:
        if request.user_agent.is_mobile == True:
            device_type = "mobile"
        elif request.user_agent.is_tablet == True:
            device_type = "tablet"
        elif request.user_agent.is_pc == True:
            device_type = "computer"
        elif request.user_agent.is_bot == True:
            device_type = "bot"
        else:
            device_type = "other"
    except:
        device_type = "other"
    try:
        os_family = request.user_agent.os.family
    except:
        os_family = None
    try:
        os_version = request.user_agent.os.version_string
    except:       
        os_version = None
    try:
        browser_family = request.user_agent.browser.family
    except:    
        browser_family = None
    try:
        browser_version = request.user_agent.browser.version_string
    except:
        browser_version = None
    try:
        ip = request.META.get('REMOTE_ADDR', None)
    except:
        ip = None
    if admin_id == 'root':
        Admins_Sessions.objects.create(is_root=True, session_id=session.session_key)
    else:
        Admins_Sessions.objects.create(
            admin_id=admin_id,
            session_id=session.session_key,
            device_family=device_family,
            device_type=device_type,
            os_family=os_family,
            os_version=os_version,
            browser_family=browser_family,
            browser_version=browser_version,
            ip=ip
        )

def mark_admission_enquiry_seen(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'view_admission_enquiry')
        required_flds = ['enquiry_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            enquiry_id = inpvr['flds']['enquiry_id']
        
            if validate_id(enquiry_id) == 'success':
                try:
                    Admission_Enquiries.objects.filter(id=enquiry_id).update(
                        is_seen=True
                    )
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def mark_contact_alert_seen(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'view_contact_alert')
        required_flds = ['contact_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            contact_id = inpvr['flds']['contact_id']
        
            if validate_id(contact_id) == 'success':
                try:
                    Contacts.objects.filter(id=contact_id).update(
                        is_seen=True
                    )
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def delete_gallary_file(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'delete_gallary_file')
        required_flds = ['file_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            file_id = inpvr['flds']['file_id']
        
            if validate_id(file_id) == 'success':
                try:
                    Gallary.objects.filter(id=file_id).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def delete_gallary_group(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'delete_gallary_group')
        required_flds = ['group_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            group_id = inpvr['flds']['group_id']
        
            if validate_id(group_id) == 'success':
                try:
                    Gallary_Groups.objects.filter(id=group_id).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def delete_notice(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'delete_notice')
        required_flds = ['notice_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            notice_id = inpvr['flds']['notice_id']
        
            if validate_id(notice_id) == 'success':
                try:
                    Notices.objects.filter(id=notice_id).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def get_notice_views(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'view_notice')
        required_flds = ['notice_id', 'upto']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            frm = inpvr['flds']
            notice_id = frm['notice_id']
            upto = frm['upto']
        
            if validate_id(notice_id) == 'success' and validate_number(upto) == 'success':
                try:
                    today_date = localtime().astimezone(tz=pytz.timezone('Asia/Kolkata'))
                    pages_views_upto = 30
                    fetch_date_after = today_date - timedelta(days=pages_views_upto-1)
                    resp['data']['views'] = Pages_Views.objects.filter(
                        type='notice',
                        notice__id=notice_id,
                        timestamp__gte=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC),
                    ).count()
                    if 'superadmin' in resp['session']['permissions']:
                        resp['data']['url'] = f'/admin/pages-views/notices/{notice_id}/'
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def delete_static_page(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'delete_static_page')
        required_flds = ['page_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            page_id = inpvr['flds']['page_id']
        
            if validate_id(page_id) == 'success':
                try:
                    Static_Pages.objects.filter(id=page_id).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def get_static_page_views(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'superadmin')
        required_flds = ['page_id', 'upto']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            frm = inpvr['flds']
            page_id = frm['page_id']
            upto = frm['upto']
        
            if validate_id(page_id) == 'success' and validate_number(upto) == 'success':
                try:
                    today_date = localtime().astimezone(tz=pytz.timezone('Asia/Kolkata'))
                    pages_views_upto = 30
                    fetch_date_after = today_date - timedelta(days=pages_views_upto-1)
                    resp['data']['views'] = Pages_Views.objects.filter(
                        type='static',
                        static_page__id=page_id,
                        timestamp__gte=datetime(year=fetch_date_after.year, month=fetch_date_after.month, day=fetch_date_after.day, tzinfo=pytz.UTC),
                    ).count()
                    if 'superadmin' in resp['session']['permissions']:
                        resp['data']['url'] = f'/admin/pages-views/static/{page_id}/'
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def delete_admin(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'superadmin')
        required_flds = ['admin_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            admin_id = inpvr['flds']['admin_id']
        
            if validate_id(admin_id) == 'success':
                try:
                    Admins.objects.filter(id=admin_id).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def logout_admin_session(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'superadmin')
        required_flds = ['session_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            session_id = inpvr['flds']['session_id']
        
            if validate_id(session_id) == 'success':
                try:
                    session_db = Admins_Sessions.objects.filter(id=session_id).values('session__session_key').first()
                    if session_db:
                        SessionStore(session_db['session__session_key']).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def logout_all_admin_session(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'superadmin')
        required_flds = ['admin_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            admin_id = inpvr['flds']['admin_id']
        
            if validate_id(admin_id) == 'success':
                try:
                    sessions_db = Admins_Sessions.objects.filter(admin__id=admin_id).values('session__session_key')
                    for session_db in sessions_db:
                        SessionStore(session_db['session__session_key']).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def delete_home_slide(request):
    if request.method == 'POST':
        resp = admin_api_resp(request, 'delete_home_slide')
        required_flds = ['slide_id']
        inpvr = json_frm(request=request, required_flds=required_flds)
        if inpvr['correct'] and resp['permitted']:
            slide_id = inpvr['flds']['slide_id']
        
            if validate_id(slide_id) == 'success':
                try:
                    Home_Slides.objects.filter(id=slide_id).delete()
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()