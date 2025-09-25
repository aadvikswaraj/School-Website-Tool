from django.urls import path, include

urlpatterns = [
    path('', include('core.api_urls')),
    path('admin/', include('webadmin.api_urls'))
]