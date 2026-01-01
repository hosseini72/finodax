"""
URL configuration for finodax project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from finodax_home import admin_views


admin.site.site_header = "FINODAX Admin"
admin.site.site_title = "FINODAX Admin Portal"
admin.site.index_title = "Welcome to FINODAX Admin Portal"

urlpatterns = [
    path("control-panel/admin/", admin.site.urls),
    path('tinymce/', include('tinymce.urls')),
    path('tinymce/upload_image/', admin_views.upload_image, name='tinymce_upload_image'),
    path('tinymce/upload_media/', admin_views.upload_media, name='tinymce_upload_media'),
    path('', include('finodax_home.urls')),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)