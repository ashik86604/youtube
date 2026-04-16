import uuid
from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """Extended user profile with YouTube-specific fields."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    # Profile fields
    bio = models.TextField(blank=True, max_length=500)
    avatar = models.URLField(blank=True)
    cover_image = models.URLField(blank=True)
    
    # Statistics
    total_views = models.BigIntegerField(default=0)
    total_subscribers = models.IntegerField(default=0)
    total_videos = models.IntegerField(default=0)
    
    # Account settings
    is_verified = models.BooleanField(default=False)
    is_creator = models.BooleanField(default=False)
    allow_comments = models.BooleanField(default=True)
    allow_messages = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"


class Channel(models.Model):
    """Creator Channel model."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    creator = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='channel')
    
    # Channel info
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    avatar = models.URLField(blank=True)
    cover_image = models.URLField(blank=True)
    
    # Channel settings
    is_monetized = models.BooleanField(default=False)
    is_brand_account = models.BooleanField(default=False)
    
    # Statistics
    subscriber_count = models.IntegerField(default=0)
    video_count = models.IntegerField(default=0)
    total_views = models.BigIntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class Subscription(models.Model):
    """Subscription model - user subscribes to a channel."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    subscriber = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='subscriptions')
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='subscribers')
    
    # Settings
    notification_enabled = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('subscriber', 'channel')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.subscriber.user.username} → {self.channel.name}"
