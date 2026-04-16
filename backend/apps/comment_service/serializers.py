from rest_framework import serializers
from apps.auth_service.serializers import UserProfileSerializer
from .models import Comment, CommentLike


class CommentLikeSerializer(serializers.ModelSerializer):
    """Comment like serializer."""
    class Meta:
        model = CommentLike
        fields = ['id', 'like_type', 'created_at']
        read_only_fields = ['id', 'created_at']


class CommentSerializer(serializers.ModelSerializer):
    """Comment serializer with nested replies."""
    author = UserProfileSerializer(read_only=True)
    replies = serializers.SerializerMethodField()
    
    class Meta:
        model = Comment
        fields = [
            'id', 'video', 'author', 'text', 'parent_comment',
            'likes', 'dislikes', 'reply_count', 'replies',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'likes', 'dislikes', 'reply_count', 'created_at', 'updated_at']
    
    def get_replies(self, obj):
        """Get nested replies."""
        if obj.parent_comment is None:  # Only load replies for top-level comments
            replies = obj.replies.all()[:10]  # Limit to 10 for performance
            return CommentSerializer(replies, many=True).data
        return []


class CommentCreateSerializer(serializers.ModelSerializer):
    """Create/update comment serializer."""
    class Meta:
        model = Comment
        fields = ['text', 'parent_comment']


class CommentDetailSerializer(CommentSerializer):
    """Detailed comment serializer."""
    pass
