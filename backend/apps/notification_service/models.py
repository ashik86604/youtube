import uuid
from django.db import models
from apps.auth_service.models import UserProfile, Channel
from apps.video_service.models import Video
from apps.comment_service.models import Comment


class Notification(models.Model):
    """Notification model."""
    
    TYPE_CHOICES = [
        ('new_upload', 'New Upload'),
        ('comment', 'Comment'),
        ('reply', 'Reply'),
        ('like', 'Like'),
        ('subscription', 'Subscription'),
        ('mention', 'Mention'),
        ('system', 'System'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    recipient = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='notifications')
    
    # Notification content
    notification_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    
    # Related objects
    actor = models.ForeignKey(UserProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications_created')
    video = models.ForeignKey(Video, on_delete=models.CASCADE, null=True, blank=True)
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, null=True, blank=True)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True)
    
    # Status
    is_read = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['recipient', '-created_at']),
            models.Index(fields=['recipient', 'is_read']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.recipient.user.username}"


class NotificationPreference(models.Model):
    """User notification preferences."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='notification_preference')
    
    # Notification toggles
    new_uploads = models.BooleanField(default=True)
    comments = models.BooleanField(default=True)
    replies = models.BooleanField(default=True)
    likes = models.BooleanField(default=True)
    subscriptions = models.BooleanField(default=True)
    mentions = models.BooleanField(default=True)
    
    # Notification channels
    email_notifications = models.BooleanField(default=False)
    push_notifications = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Notification preferences for {self.user.user.username}"
