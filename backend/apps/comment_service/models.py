import uuid
from django.db import models
from apps.auth_service.models import UserProfile
from apps.video_service.models import Video


class Comment(models.Model):
    """Comment model with support for nested replies."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='comments')
    
    # Comment content
    text = models.TextField(max_length=5000)
    
    # Nested replies
    parent_comment = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies'
    )
    
    # Statistics
    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)
    reply_count = models.IntegerField(default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['video', '-created_at']),
            models.Index(fields=['parent_comment', '-created_at']),
        ]
    
    def __str__(self):
        return f"Comment by {self.author.user.username} on {self.video.title}"


class CommentLike(models.Model):
    """Like/Dislike for comments."""
    LIKE_TYPE_CHOICES = [
        ('like', 'Like'),
        ('dislike', 'Dislike'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='comment_likes')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    
    like_type = models.CharField(max_length=10, choices=LIKE_TYPE_CHOICES)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('comment', 'user')
    
    def __str__(self):
        return f"{self.user.user.username} - {self.like_type} on comment"
