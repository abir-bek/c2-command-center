import os
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include

admin_url = os.environ.get('ADMIN_URL', 'admin-secret-portal')

urlpatterns = [
    path(f'{admin_url}/', admin.site.urls),
     path('', include('authenticate.urls')),
     path('poste', include('poste.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
