import re
from django.shortcuts import HttpResponse, redirect, render

def api_error_404():
    return HttpResponse('<h1>(404) Page Not Found</h1>', status=404)

def api_error_405():
    return HttpResponse('<h1>(405) Method Not Allowed</h1>', status=405)

def api_error_404():
    return HttpResponse('<h1>(404) Page Not Found</h1>', status=404)

def api_error_405():
    return HttpResponse('<h1>(405) Method Not Allowed</h1>', status=405)

def redirect_admin_login(url=None):
    if url == None:
        return redirect(f'/admin/login/')
    else:
        return redirect(f'/admin/login/?redirect={url}')

def error_404():
    return HttpResponse('<h1>(404) Page Not Found</h1>', status=404)

def error_405():
    return HttpResponse('<h1>(405) Method Not Allowed</h1>', status=404)

def admin_error_404():
    return HttpResponse('<h1>(404) Page Not Found</h1>', status=404)

def admin_error_405():
    return HttpResponse('<h1>(405) Method Not Allowed</h1>', status=404)

def admin_error_403(request, context):
    return render(request, 'admin/errors/permission-error-v1.html', context=context, status=403)