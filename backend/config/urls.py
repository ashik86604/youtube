"""
URL Configuration for YouTube Clone project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('apps.auth_service.urls')),
    path('api/v1/videos/', include('apps.video_service.urls')),
    path('api/v1/comments/', include('apps.comment_service.urls')),
    path('api/v1/recommendations/', include('apps.recommendation_service.urls')),
    path('api/v1/notifications/', include('apps.notification_service.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
