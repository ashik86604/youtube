from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VideoViewSet, CategoryViewSet, VideoTagViewSet,
    WatchHistoryViewSet, ShortsViewSet
)

router = DefaultRouter()
router.register(r'videos', VideoViewSet, basename='video')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'tags', VideoTagViewSet, basename='tag')
router.register(r'watch-history', WatchHistoryViewSet, basename='watch-history')
router.register(r'shorts', ShortsViewSet, basename='shorts')

urlpatterns = [
    path('', include(router.urls)),
]
