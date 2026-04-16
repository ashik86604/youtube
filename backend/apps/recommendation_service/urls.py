from django.urls import path
from .views import get_recommendations, get_trending, get_related_videos

urlpatterns = [
    path('', get_recommendations, name='recommendations'),
    path('trending/', get_trending, name='trending'),
    path('related/', get_related_videos, name='related-videos'),
]
