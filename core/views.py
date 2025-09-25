from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template import context
from bdps.errors import api_error_404, error_404, error_405
from core.models import Gallary, Home_Slides, Notices, Pages_Views, Static_Pages
import json
from bdps.settings import MEDIA_URL, gallary_types
from bdps.json_utils_path import school_info_path
from django.core.files.images import get_image_dimensions
from PIL import Image as PIL_Image

def tempresp():
    with open(school_info_path, 'r') as fp:
        context = {'school_info':json.load(fp)}
        return context

def home(request):
    if request.method == 'GET':
        context = tempresp()
        slides_db = Home_Slides.objects.filter(is_active=True).values('title', 'image', 'url', 'target_blank').order_by('-last_updated')
        for slide_db in slides_db:
            slide_db['image'] = MEDIA_URL+slide_db['image']
        context['slides'] = slides_db
        notices_db = Notices.objects.all().values('id', 'title', 'timestamp').order_by('-timestamp')[:10]
        context['notices'] = notices_db
        gallary_db = Gallary.objects.filter(type='image', is_active=True, group__is_active=True).values('id', 'group__only_for', 'title', 'file').order_by('-last_updated')[:10]
        for file_db in gallary_db:
            file_db['file'] = MEDIA_URL+file_db['file']
        context['gallary'] = gallary_db
        Pages_Views.objects.create(type='home')
        return render(request, 'home/home-v1.html',context)
    else:
        return error_405()

def tinymce(request):
    if request.method == 'GET':
        return render(request, 'tinymce.html')
    else:
        return error_405()

def gallary(request, gallary_type):
    if request.method == 'GET':
        context = tempresp()
        all_gallary_types = ['photos', 'videos', 'media']
        if gallary_type in all_gallary_types:
            if gallary_type != 'media':
                gallary_type = gallary_type[:len(gallary_type)-1]
            context['gallary_title'] = gallary_type.capitalize()
            
            if gallary_type == 'photo':
                files_db = Gallary.objects.filter(type='image', is_active=True, group__is_active=True).order_by('-last_updated', '-group__last_updated').values('type', 'title', 'group__id', 'group__only_for', 'file', 'group__title')
                for item in files_db:
                    if 'photo_video' not in item['group__only_for']:
                        item['got'] = True
            elif gallary_type == 'video':
                files_db = Gallary.objects.filter(type='video', is_active=True, group__is_active=True).order_by('-last_updated', '-group__last_updated').values('type', 'title', 'group__id', 'group__only_for', 'file', 'group__title')
            elif gallary_type == 'media':
                files_db = Gallary.objects.filter(type='image', is_active=True, group__is_active=True).order_by('-last_updated', '-group__last_updated').values('type', 'title', 'group__id', 'group__only_for', 'file', 'group__title')
                for item in files_db:
                    if 'media' not in item['group__only_for']:
                        item['got'] = True
            groups_files = []
            pswp_files = []
            for file_db in files_db:
                group_files = {'group':{'id':file_db['group__id'], 'title':file_db['group__title']}, 'files':[]}
                for item in files_db:
                    if item['group__id'] == file_db['group__id'] and not item.get('got', None):
                        group_files_file = {
                            'title':item['title'],
                            'type':item['type'],
                            'file':MEDIA_URL+item['file']
                        }
                        if item['type'] == 'image':
                            group_files_file['index'] = len(pswp_files)
                            img = PIL_Image.open((MEDIA_URL+item['file'])[1:])
                            width, height = img.size
                            pswp_files.append({
                                'src': MEDIA_URL+item['file'],
                                'w': width,
                                'h': height
                            })
                        group_files['files'].append(group_files_file)
                        item['got'] = True
                if len(group_files['files']) != 0:
                    groups_files.append(group_files)
            context['groups'] = groups_files
            context['pswp_files'] = json.dumps(pswp_files)
            Pages_Views.objects.create(type=gallary_type+'_gallary')
            return render(request, 'gallary/gallary-v1.html', context)
        else:
            return error_404()
    else:
        return error_405()

def admission_enquiry(request):
    if request.method == 'GET':
        context = tempresp()
        Pages_Views.objects.create(type='admission_enquiry')
        return render(request, 'admission-enquiry/admission-enquiry-v1.html', context)
    else:
        return error_405()

def contact(request):
    if request.method == 'GET':
        context = tempresp()
        Pages_Views.objects.create(type='contact')
        return render(request, 'contact/contact-v1.html', context)
    else:
        return error_405()

def pay_fees(request):
    if request.method == 'GET':
        context = tempresp()
        Pages_Views.objects.create(type='pay_fees')
        return redirect(context['school_info']['pay_fees_url'])
    else:
        return error_404()

def static_page(request, slug):
    if request.method == 'GET':
        context = tempresp()
        page_db = Static_Pages.objects.filter(slug=slug, is_active=True).values('id', 'title', 'slug', 'image', 'content').first()
        if page_db:
            if page_db['image']:
                page_db['image'] = MEDIA_URL+page_db['image']
            context['page'] = page_db
            Pages_Views.objects.create(type='static', static_page_id=page_db['id'])
            return render(request, 'static-page/static-page-v1.html', context)
        else:
            return error_404()
    else:
        return error_404()
    
def notices(request):
    if request.method == 'GET':
        context = tempresp()
        notices_db = Notices.objects.all().values('id', 'title', 'timestamp').order_by('-timestamp')
        context['notices'] = notices_db
        Pages_Views.objects.create(type='notices')
        return render(request, 'notices/notices-v1.html', context)
    else:
        return error_404()
    
def notice(request, id):
    if request.method == 'GET':
        context = tempresp()
        notice_db = Notices.objects.filter(id=id).order_by('-timestamp').values('id', 'title', 'content', 'attachment', 'timestamp').first()
        if notice_db:
            if notice_db['attachment']:
                notice_db['attachment'] = MEDIA_URL+notice_db['attachment']
            context['notice'] = notice_db
            Pages_Views.objects.create(type='notice', notice_id=notice_db['id'])
            return render(request, 'notices/notice-v1.html', context)
        else:
            return error_404()
    else:
        return error_404()

def developer_contact(request):
    if request.method == 'GET':
        context = tempresp()
        return render(request, 'developer-contact/developer-contact-v1.html', context)
    else:
        return error_404()