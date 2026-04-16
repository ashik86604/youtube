from rest_framework import serializers
from .models import Video, Category, VideoTag, Like, WatchHistory, Shorts
from apps.auth_service.serializers import ChannelSerializer


class CategorySerializer(serializers.ModelSerializer):
    """Category serializer."""
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'icon_url', 'created_at']
        read_only_fields = ['id', 'created_at']


class VideoTagSerializer(serializers.ModelSerializer):
    """Video tag serializer."""
    class Meta:
        model = VideoTag
        fields = ['id', 'name', 'slug']
        read_only_fields = ['id']


class VideoSerializer(serializers.ModelSerializer):
    """Video serializer."""
    channel = ChannelSerializer(read_only=True)
    tags = VideoTagSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)
    
    class Meta:
        model = Video
        fields = [
            'id', 'channel', 'title', 'description', 'category', 'tags',
            'video_url', 'thumbnail_url', 'duration', 'resolution',
            'status', 'is_monetized', 'allow_comments', 'allow_likes',
            'views', 'likes', 'dislikes', 'comment_count',
            'created_at', 'updated_at', 'published_at'
        ]
        read_only_fields = [
            'id', 'channel', 'views', 'likes', 'dislikes',
            'comment_count', 'created_at', 'updated_at'
        ]


class VideoCreateUpdateSerializer(serializers.ModelSerializer):
    """Video create/update serializer."""
    tag_ids = serializers.PrimaryKeyRelatedField(
        queryset=VideoTag.objects.all(),
        many=True,
        write_only=True,
        required=False
    )
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        write_only=True,
        required=False
    )
    
    class Meta:
        model = Video
        fields = [
            'title', 'description', 'category_id', 'tag_ids',
            'video_url', 'thumbnail_url', 'duration', 'resolution',
            'status', 'is_monetized', 'allow_comments', 'allow_likes'
        ]
    
    def create(self, validated_data):
        tag_ids = validated_data.pop('tag_ids', [])
        category_id = validated_data.pop('category_id', None)
        
        video = Video.objects.create(**validated_data)
        if tag_ids:
            video.tags.set(tag_ids)
        if category_id:
            video.category = category_id
            video.save()
        
        return video
    
    def update(self, instance, validated_data):
        tag_ids = validated_data.pop('tag_ids', None)
        category_id = validated_data.pop('category_id', None)
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        if tag_ids is not None:
            instance.tags.set(tag_ids)
        if category_id:
            instance.category = category_id
        
        instance.save()
        return instance


class LikeSerializer(serializers.ModelSerializer):
    """Like serializer."""
    class Meta:
        model = Like
        fields = ['id', 'user', 'like_type', 'created_at']
        read_only_fields = ['id', 'created_at']


class WatchHistorySerializer(serializers.ModelSerializer):
    """Watch history serializer."""
    video = VideoSerializer(read_only=True)
    
    class Meta:
        model = WatchHistory
        fields = [
            'id', 'video', 'watch_duration', 'resume_position',
            'completed', 'created_at', 'updated_at', 'last_watched'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ShortsSerializer(serializers.ModelSerializer):
    """Shorts serializer."""
    channel = ChannelSerializer(read_only=True)
    tags = VideoTagSerializer(many=True, read_only=True)
    
    class Meta:
        model = Shorts
        fields = [
            'id', 'channel', 'title', 'description', 'tags',
            'video_url', 'thumbnail_url', 'duration',
            'status', 'views', 'likes', 'shares',
            'created_at', 'updated_at', 'published_at'
        ]
        read_only_fields = [
            'id', 'channel', 'views', 'likes', 'shares',
            'created_at', 'updated_at'
        ]
