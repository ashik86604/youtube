from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.utils import timezone
from django.db.models import Q
from django.contrib.contenttypes.models import ContentType

from .models import Video, Category, VideoTag, Like, WatchHistory, Shorts
from .serializers import (
    VideoSerializer, VideoCreateUpdateSerializer, CategorySerializer,
    VideoTagSerializer, LikeSerializer, WatchHistorySerializer,
    ShortsSerializer
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Category viewset."""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class VideoTagViewSet(viewsets.ReadOnlyModelViewSet):
    """Video tag viewset."""
    queryset = VideoTag.objects.all()
    serializer_class = VideoTagSerializer
    permission_classes = [AllowAny]
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class VideoViewSet(viewsets.ModelViewSet):
    """Video viewset."""
    queryset = Video.objects.filter(status='published').order_by('-published_at')
    serializer_class = VideoSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'tags__name']
    ordering_fields = ['views', 'created_at', 'published_at']
    ordering = ['-published_at']
    
    def get_queryset(self):
        """Override queryset to filter based on user authentication and permissions."""
        queryset = Video.objects.all()
        
        if self.request.user.is_authenticated:
            # Users can see their own drafts/unlisted
            user_channel_ids = [self.request.user.profile.channel.id]
            queryset = queryset.filter(
                Q(status='published') | Q(channel_id__in=user_channel_ids)
            )
        else:
            # Unauthenticated users only see published
            queryset = queryset.filter(status='published')
        
        return queryset
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return VideoCreateUpdateSerializer
        return VideoSerializer
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def upload(self, request):
        """Upload a new video."""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            # Associate with user's channel
            if not hasattr(request.user.profile, 'channel'):
                return Response(
                    {'error': 'User must create a channel first'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            video = serializer.save(channel=request.user.profile.channel)
            request.user.profile.channel.video_count += 1
            request.user.profile.channel.save()
            
            return Response(
                VideoSerializer(video).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def view(self, request, pk=None):
        """View a video and increment view count."""
        try:
            video = self.get_object()
            video.views += 1
            video.save()
            
            # Track watch history
            if request.user.is_authenticated:
                WatchHistory.objects.update_or_create(
                    user=request.user.profile,
                    video=video,
                    defaults={'last_watched': timezone.now()}
                )
            
            serializer = self.get_serializer(video)
            return Response(serializer.data)
        except Video.DoesNotExist:
            return Response({'error': 'Video not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        """Like a video."""
        try:
            video = self.get_object()
            like_type = request.data.get('like_type', 'like')  # 'like' or 'dislike'
            
            content_type = ContentType.objects.get_for_model(Video)
            like_obj, created = Like.objects.get_or_create(
                user=request.user.profile,
                content_type=content_type,
                object_id=video.id,
                defaults={'like_type': like_type}
            )
            
            if not created:
                # Update existing like
                old_type = like_obj.like_type
                like_obj.like_type = like_type
                like_obj.save()
                
                # Update counts
                if old_type == 'like':
                    video.likes = max(0, video.likes - 1)
                else:
                    video.dislikes = max(0, video.dislikes - 1)
            
            # Update counts
            if like_type == 'like':
                video.likes += 1
            else:
                video.dislikes += 1
            
            video.save()
            return Response({'message': f'Video {like_type}d'})
        except Video.DoesNotExist:
            return Response({'error': 'Video not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def unlike(self, request, pk=None):
        """Unlike a video."""
        try:
            video = self.get_object()
            content_type = ContentType.objects.get_for_model(Video)
            like_obj = Like.objects.filter(
                user=request.user.profile,
                content_type=content_type,
                object_id=video.id
            ).first()
            
            if like_obj:
                like_type = like_obj.like_type
                like_obj.delete()
                
                if like_type == 'like':
                    video.likes = max(0, video.likes - 1)
                else:
                    video.dislikes = max(0, video.dislikes - 1)
                
                video.save()
                return Response({'message': 'Like removed'})
            
            return Response(
                {'error': 'No like found'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Video.DoesNotExist:
            return Response({'error': 'Video not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def recommended(self, request):
        """Get recommended videos based on watch history and subscriptions."""
        user = request.user.profile
        
        # Get watch history
        watched_videos = WatchHistory.objects.filter(user=user).values_list('video_id', flat=True)
        
        # Get subscribed channels
        subscribed_channels = user.subscriptions.values_list('channel_id', flat=True)
        
        # Recommend videos from subscribed channels
        recommended = Video.objects.filter(
            status='published',
            channel_id__in=subscribed_channels
        ).exclude(
            id__in=watched_videos
        ).order_by('-published_at')[:20]
        
        serializer = self.get_serializer(recommended, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def trending(self, request):
        """Get trending videos."""
        trending = Video.objects.filter(
            status='published'
        ).order_by('-views')[:20]
        
        serializer = self.get_serializer(trending, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search videos by keyword."""
        query = request.query_params.get('q', '')
        category = request.query_params.get('category', None)
        
        videos = Video.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(tags__name__icontains=query),
            status='published'
        ).distinct()
        
        if category:
            videos = videos.filter(category__slug=category)
        
        serializer = self.get_serializer(videos, many=True)
        return Response({'count': videos.count(), 'results': serializer.data})


class WatchHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Watch history viewset."""
    serializer_class = WatchHistorySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering = ['-last_watched']
    
    def get_queryset(self):
        return WatchHistory.objects.filter(user=self.request.user.profile)
    
    @action(detail=False, methods=['post'])
    def track(self, request):
        """Track video watch progress."""
        video_id = request.data.get('video_id')
        watch_duration = request.data.get('watch_duration', 0)
        resume_position = request.data.get('resume_position', 0)
        completed = request.data.get('completed', False)
        
        try:
            video = Video.objects.get(id=video_id)
            watch_history, created = WatchHistory.objects.get_or_create(
                user=request.user.profile,
                video=video
            )
            watch_history.watch_duration = watch_duration
            watch_history.resume_position = resume_position
            watch_history.completed = completed
            watch_history.save()
            
            return Response(WatchHistorySerializer(watch_history).data)
        except Video.DoesNotExist:
            return Response({'error': 'Video not found'}, status=status.HTTP_404_NOT_FOUND)


class ShortsViewSet(viewsets.ModelViewSet):
    """Shorts (vertical short video) viewset."""
    queryset = Shorts.objects.filter(status='published').order_by('-published_at')
    serializer_class = ShortsSerializer
    permission_classes = [AllowAny]
    filter_backends = [filters.OrderingFilter]
    ordering = ['-published_at']
    
    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Shorts.objects.filter(
                Q(status='published') |
                Q(channel__creator__user=self.request.user)
            ).order_by('-published_at')
        return Shorts.objects.filter(status='published').order_by('-published_at')
    
    @action(detail=True, methods=['get'])
    def view(self, request, pk=None):
        """View a short and increment view count."""
        try:
            short = self.get_object()
            short.views += 1
            short.save()
            
            serializer = self.get_serializer(short)
            return Response(serializer.data)
        except Shorts.DoesNotExist:
            return Response({'error': 'Short not found'}, status=status.HTTP_404_NOT_FOUND)
