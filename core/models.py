import os
from pyexpat import model
from django.contrib.sessions.models import Session
from email.utils import localtime
from django.db import models
from django.dispatch import receiver

class Admins(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50)
    password = models.TextField()
    name = models.CharField(max_length=50, null=True, blank=True)
    phone = models.CharField(max_length=10)
    email = models.EmailField(max_length=320, null=True,blank=True)
    designation = models.CharField(max_length=50)
    city = models.CharField(max_length=100,null=True, blank=True)
    state = models.CharField(max_length=50, null=True, blank=True)
    is_superadmin = models.BooleanField(default=False)
    permissions = models.JSONField(null=True, blank=True)
    is_active = models.BooleanField(default=False)
    last_updated = models.DateTimeField(default=localtime)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'admins'

class Admins_Sessions(models.Model):
    id = models.AutoField(primary_key=True)
    is_root = models.BooleanField(default=False)
    ip = models.CharField(max_length=50, null=True, blank=True)
    device_family=models.CharField(max_length=100, null=True, blank=True)
    device_type=models.CharField(max_length=100, null=True, blank=True)
    os_family=models.CharField(max_length=100, null=True, blank=True)
    os_version=models.CharField(max_length=100, null=True, blank=True)
    browser_family=models.CharField(max_length=100, null=True, blank=True)
    browser_version=models.CharField(max_length=100, null=True, blank=True)
    admin = models.ForeignKey(to=Admins, on_delete=models.CASCADE, db_column='admin', null=True, blank=True)
    session = models.ForeignKey(to=Session, on_delete=models.CASCADE, db_column='session')
    timestamp = models.DateTimeField(default=localtime)
    
    class Meta:
        db_table = 'admin_user_sessions'
        managed = True

class Home_Slides(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(unique=True, max_length=100)
    image = models.ImageField(upload_to='home-slides/', null=True, blank=True)
    url = models.CharField(max_length=500, null=True, blank=True)
    target_blank = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    last_updated = models.DateTimeField(default=localtime)
    timestamp = models.DateTimeField(default=localtime)
    
    class Meta:
        managed = True
        db_table = 'home_slides'

@receiver(models.signals.post_delete, sender=Home_Slides)
def auto_delete_file_on_delete_home_slide(sender, instance, **kwargs):
    '''
    Deletes file from filesystem
    when corresponding `MediaFile` object is deleted.
    '''
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)

@receiver(models.signals.pre_save, sender=Home_Slides)
def auto_delete_file_on_change_home_slide(sender, instance, **kwargs):
    '''
    Deletes old file from filesystem
    when corresponding `MediaFile` object is updated
    with new file.
    '''
    if not instance.id:
        return False

    try:
        old_file = Home_Slides.objects.get(id=instance.id).image
    except Home_Slides.DoesNotExist:
        return False

    new_file = instance.image
    if not old_file == new_file:
        if old_file and os.path.isfile(old_file.path):
            os.remove(old_file.path)

class Notices(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    content = models.TextField()
    attachment = models.FileField(upload_to='notices/', null=True, blank=True)
    last_updated = models.DateTimeField(default=localtime)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'notices'
        
@receiver(models.signals.post_delete, sender=Notices)
def auto_delete_file_on_delete_notice(sender, instance, **kwargs):
    '''
    Deletes file from filesystem
    when corresponding `MediaFile` object is deleted.
    '''
    if instance.attachment:
        if os.path.isfile(instance.attachment.path):
            os.remove(instance.attachment.path)

@receiver(models.signals.pre_save, sender=Notices)
def auto_delete_file_on_change_notice(sender, instance, **kwargs):
    '''
    Deletes old file from filesystem
    when corresponding `MediaFile` object is updated
    with new file.
    '''
    if not instance.id:
        return False

    try:
        old_file = Notices.objects.get(id=instance.id).attachment
    except Notices.DoesNotExist:
        return False

    new_file = instance.attachment
    if not old_file == new_file:
        if old_file and os.path.isfile(old_file.path):
            os.remove(old_file.path)

class Gallary_Groups(models.Model):
    id = models.AutoField(primary_key=True)
    only_for = models.JSONField()
    title = models.CharField(unique=True, max_length=100)
    is_active = models.BooleanField(default=False)
    last_updated = models.DateTimeField(default=localtime)
    timestamp = models.DateTimeField(default=localtime)
    
    class Meta:
        managed = True
        db_table = 'gallary_groups'

class Gallary(models.Model):
    id = models.AutoField(primary_key=True)
    group = models.ForeignKey(to=Gallary_Groups, on_delete=models.CASCADE, db_column='group', null=True, blank=True)
    type = models.CharField(max_length=10)
    title = models.CharField(unique=True, max_length=100)
    file = models.FileField(upload_to='gallary/', null=True, blank=True)
    is_active = models.BooleanField(default=False)
    last_updated = models.DateTimeField(default=localtime)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'gallary'
                
@receiver(models.signals.post_delete, sender=Gallary)
def auto_delete_file_on_delete_gallary_file(sender, instance, **kwargs):
    '''
    Deletes file from filesystem
    when corresponding `MediaFile` object is deleted.
    '''
    if instance.file:
        if os.path.isfile(instance.file.path):
            os.remove(instance.file.path)

@receiver(models.signals.pre_save, sender=Gallary)
def auto_delete_file_on_change_gallary_file(sender, instance, **kwargs):
    '''
    Deletes old file from filesystem
    when corresponding `MediaFile` object is updated
    with new file.
    '''
    if not instance.id:
        return False

    try:
        old_file = Gallary.objects.get(id=instance.id).file
    except Gallary.DoesNotExist:
        return False

    new_file = instance.file
    if not old_file == new_file:
        if old_file and os.path.isfile(old_file.path):
            os.remove(old_file.path)

class Static_Pages(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(unique=True, max_length=100)
    slug = models.SlugField(unique=True, max_length=100)
    image = models.ImageField(upload_to='static-pages/', null=True, blank=True)
    content = models.TextField()
    is_active = models.BooleanField(default=False)
    last_updated = models.DateTimeField(default=localtime)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'Static_Pages'
                
@receiver(models.signals.post_delete, sender=Static_Pages)
def auto_delete_file_on_delete_static_page(sender, instance, **kwargs):
    '''
    Deletes file from filesystem
    when corresponding `MediaFile` object is deleted.
    '''
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)

@receiver(models.signals.pre_save, sender=Static_Pages)
def auto_delete_file_on_change_static_page(sender, instance, **kwargs):
    '''
    Deletes old file from filesystem
    when corresponding `MediaFile` object is updated
    with new file.
    '''
    if not instance.id:
        return False

    try:
        old_file = Static_Pages.objects.get(id=instance.id).image
    except Static_Pages.DoesNotExist:
        return False

    new_file = instance.image
    if not old_file == new_file:
        if old_file and os.path.isfile(old_file.path):
            os.remove(old_file.path)

class Contacts(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=10)
    email = models.EmailField(max_length=320, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    is_seen = models.BooleanField(default=False)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'contacts'

class Admission_Enquiries(models.Model):
    id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    grade = models.CharField(max_length=5, null=True, blank=True)
    phone = models.CharField(max_length=10)
    email = models.EmailField(max_length=320, null=True, blank=True)
    is_seen = models.BooleanField(default=False)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'admission_enquiries'

class Pages_Views(models.Model):
    id = models.AutoField(primary_key=True)
    type = models.CharField(max_length=20)
    static_page = models.ForeignKey(to=Static_Pages, on_delete=models.CASCADE, db_column='static_page', null=True, blank=True)
    notice = models.ForeignKey(to=Notices, on_delete=models.CASCADE, db_column='notice', null=True, blank=True)
    timestamp = models.DateTimeField(default=localtime)

    class Meta:
        managed = True
        db_table = 'pages_views'