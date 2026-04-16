import uuid
from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from apps.auth_service.models import Channel


class Category(models.Model):
    """Video category model."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon_url = models.URLField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class VideoTag(models.Model):
    """Video tag/hashtag model."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Video(models.Model):
    """Video model."""
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('processing', 'Processing'),
        ('published', 'Published'),
        ('unlisted', 'Unlisted'),
        ('private', 'Private'),
        ('deleted', 'Deleted'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='videos')
    
    # Metadata
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='videos')
    tags = models.ManyToManyField(VideoTag, related_name='videos', blank=True)
    
    # Media
    video_url = models.URLField()  # Supabase Storage URL
    thumbnail_url = models.URLField(blank=True)
    duration = models.IntegerField(default=0)  # in seconds
    resolution = models.CharField(max_length=20, default='1080p')
    
    # Status & Visibility
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_monetized = models.BooleanField(default=False)
    allow_comments = models.BooleanField(default=True)
    allow_likes = models.BooleanField(default=True)
    
    # Statistics
    views = models.BigIntegerField(default=0)
    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)
    comment_count = models.IntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-published_at', '-created_at']
        indexes = [
            models.Index(fields=['channel', '-published_at']),
            models.Index(fields=['status', '-published_at']),
            models.Index(fields=['-views']),
        ]
    
    def __str__(self):
        return self.title


class Like(models.Model):
    """Like model for videos and comments."""
    LIKE_TYPE_CHOICES = [
        ('like', 'Like'),
        ('dislike', 'Dislike'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Generic relation to support likes on both videos and comments
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.UUIDField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    user = models.ForeignKey('auth_service.UserProfile', on_delete=models.CASCADE, related_name='likes')
    like_type = models.CharField(max_length=10, choices=LIKE_TYPE_CHOICES)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('user', 'content_type', 'object_id')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.user.username} - {self.like_type} on {self.content_object}"


class WatchHistory(models.Model):
    """Watch history model."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('auth_service.UserProfile', on_delete=models.CASCADE, related_name='watch_history')
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='watch_history')
    
    # Watch details
    watch_duration = models.IntegerField(default=0)  # in seconds
    resume_position = models.IntegerField(default=0)  # where user left off
    completed = models.BooleanField(default=False)  # fully watched
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_watched = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('user', 'video')
        ordering = ['-last_watched']
        indexes = [
            models.Index(fields=['user', '-last_watched']),
        ]
    
    def __str__(self):
        return f"{self.user.user.username} watched {self.video.title}"


class Shorts(models.Model):
    """Shorts (vertical short video) model."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='shorts')
    
    # Metadata
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    tags = models.ManyToManyField(VideoTag, related_name='shorts', blank=True)
    
    # Media
    video_url = models.URLField()  # Supabase Storage URL
    thumbnail_url = models.URLField(blank=True)
    duration = models.IntegerField(default=0)  # in seconds
    
    # Status
    status = models.CharField(
        max_length=20,
        choices=[('draft', 'Draft'), ('published', 'Published'), ('deleted', 'Deleted')],
        default='draft'
    )
    
    # Statistics
    views = models.BigIntegerField(default=0)
    likes = models.IntegerField(default=0)
    shares = models.IntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-published_at', '-created_at']
    
    def __str__(self):
        return f"Short: {self.title}"
