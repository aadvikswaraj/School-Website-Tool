from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import api_urls

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('admin/', include('webadmin.urls')),
    path('api/', include(api_urls)),
    path('', include('core.urls'))
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)