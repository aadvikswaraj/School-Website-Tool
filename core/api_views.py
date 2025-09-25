from django.http import JsonResponse
from bdps.errors import api_error_405
from core.models import Admission_Enquiries, Contacts
from custom_filters.custom_filters_1 import remove_extraspaces
from frm_vldn.check_inp import json_frm
from frm_vldn import admission_enquiry_frm_vldn
from frm_vldn import contact_frm_vldn


def api_resp():
    return {'success':False, 'data':{}, 'error':False}


def check_admission_enquiry_frm(student_name, grade, phone, email):
    resp = {'correct':False, 'optional_flds':{}}
    if admission_enquiry_frm_vldn.validate_student_name(student_name) == 'success' and\
    admission_enquiry_frm_vldn.validate_phone(phone) == 'success':
        resp['correct'] = True
        resp['optional_flds'].update({
            'grade':admission_enquiry_frm_vldn.validate_grade(grade),
            'email':admission_enquiry_frm_vldn.validate_email(email)
        })
    return resp

def admission_enquiry(request):
    if request.method == 'POST':
        resp = api_resp()
        required_flds = ['student_name', 'phone']
        optional_flds = ['grade', 'email']
        inpvr = json_frm(request=request, required_flds=required_flds, optional_flds=optional_flds)
        if inpvr['correct']:
            frm = inpvr['flds']
            student_name = remove_extraspaces(frm['student_name'])
            phone = frm['phone']
            grade = frm['grade']
            email = frm['email'].lower()
        
            frm_vr = check_admission_enquiry_frm(
                student_name=student_name,
                grade=grade,
                phone=phone,
                email=email
            )
            if frm_vr['correct']:
                if frm_vr['optional_flds']['grade'] != 'success':
                    grade = None
                
                if frm_vr['optional_flds']['email'] != 'success':
                    email = None
                
                Admission_Enquiries.objects.create(
                    student_name=student_name,
                    grade=grade,
                    phone=phone,
                    email=email
                )
                resp['success'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()

def check_contact_frm(name, phone, email, message):
    resp = {'correct':False, 'optional_flds':{}}
    if contact_frm_vldn.validate_name(name) == 'success' and contact_frm_vldn.validate_phone(phone) == 'success' and\
    contact_frm_vldn.validate_message(message) == 'success':
        resp['correct'] = True
        resp['optional_flds'].update({
            'email':contact_frm_vldn.validate_email(email)
        })
    return resp

def contact(request):
    if request.method == 'POST':
        resp = api_resp()
        required_flds = ['name', 'phone', 'message']
        optional_flds = ['email']
        inpvr = json_frm(request=request, required_flds=required_flds, optional_flds=optional_flds)
        if inpvr['correct']:
            frm = inpvr['flds']
            name = remove_extraspaces(frm['name'])
            phone = frm['phone']
            email = frm['email'].lower()
            msg = frm['message']
        
            frm_vr = check_contact_frm(
                name=name,
                phone=phone,
                email=email,
                message=msg
            )
            if frm_vr['correct']:
                if frm_vr['optional_flds']['email'] != 'success':
                    email = None
                try:
                    Contacts.objects.create(
                        name=name,
                        phone=phone,
                        email=email,
                        message=msg
                    )
                    resp['success'] = True
                except:
                    resp['error'] = True
        return JsonResponse(resp)
    else:
        return api_error_405()