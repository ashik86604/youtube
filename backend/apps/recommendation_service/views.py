from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from apps.auth_service.models import UserProfile
from apps.video_service.models import Video, WatchHistory
from apps.video_service.serializers import VideoSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_recommendations(request):
    """
    Get personalized video recommendations based on:
    1. Watch history
    2. Liked videos
    3. Subscriptions
    4. Trending videos
    """
    user = request.user.profile
    limit = request.query_params.get('limit', 20)
    
    try:
        limit = int(limit)
    except ValueError:
        limit = 20
    
    # Get watched video IDs
    watched_ids = WatchHistory.objects.filter(
        user=user
    ).values_list('video_id', flat=True)
    
    # Get subscribed channels
    subscribed_channels = user.subscriptions.values_list('channel_id', flat=True)
    
    # Strategy 1: Get videos from subscribed channels (not yet watched)
    sub_videos = Video.objects.filter(
        status='published',
        channel_id__in=subscribed_channels
    ).exclude(
        id__in=watched_ids
    ).order_by('-published_at')[:10]
    
    # Strategy 2: Get trending videos (not yet watched)
    trending_videos = Video.objects.filter(
        status='published'
    ).exclude(
        id__in=watched_ids
    ).order_by('-views')[:10]
    
    # Strategy 3: Get videos from same categories as watched videos
    watched_videos = Video.objects.filter(id__in=watched_ids)
    watched_categories = watched_videos.values_list('category_id', flat=True).distinct()
    
    category_videos = Video.objects.filter(
        status='published',
        category_id__in=watched_categories
    ).exclude(
        id__in=watched_ids
    ).order_by('-views')[:10]
    
    # Combine and deduplicate
    recommendations = {}
    for video in sub_videos:
        recommendations[video.id] = video
    for video in category_videos:
        recommendations[video.id] = video
    for video in trending_videos:
        recommendations[video.id] = video
    
    # Convert to list and limit
    recommended_videos = list(recommendations.values())[:limit]
    
    serializer = VideoSerializer(recommended_videos, many=True)
    return Response({
        'count': len(recommended_videos),
        'recommendations': serializer.data
    })


@api_view(['GET'])
def get_trending(request):
    """Get trending videos."""
    limit = request.query_params.get('limit', 20)
    category = request.query_params.get('category', None)
    
    try:
        limit = int(limit)
    except ValueError:
        limit = 20
    
    queryset = Video.objects.filter(status='published').order_by('-views')
    
    if category:
        queryset = queryset.filter(category__slug=category)
    
    videos = queryset[:limit]
    serializer = VideoSerializer(videos, many=True)
    
    return Response({
        'count': videos.count(),
        'trending': serializer.data
    })


@api_view(['GET'])
def get_related_videos(request):
    """Get videos related to a specific video."""
    video_id = request.query_params.get('video_id')
    limit = request.query_params.get('limit', 10)
    
    if not video_id:
        return Response(
            {'error': 'video_id parameter required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        limit = int(limit)
    except ValueError:
        limit = 10
    
    try:
        video = Video.objects.get(id=video_id)
    except Video.DoesNotExist:
        return Response(
            {'error': 'Video not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Find related videos by:
    # 1. Same category
    # 2. Same tags
    # 3. Same channel
    
    related = Video.objects.filter(
        Q(category=video.category) |
        Q(tags__in=video.tags.all()) |
        Q(channel=video.channel),
        status='published'
    ).exclude(id=video_id).distinct().order_by('-views')[:limit]
    
    serializer = VideoSerializer(related, many=True)
    
    return Response({
        'count': related.count(),
        'related_videos': serializer.data
    })
