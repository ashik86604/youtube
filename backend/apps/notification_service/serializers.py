from rest_framework import serializers
from apps.auth_service.serializers import UserProfileSerializer
from .models import Notification, NotificationPreference


class NotificationSerializer(serializers.ModelSerializer):
    """Notification serializer."""
    actor = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message',
            'actor', 'video', 'channel', 'comment',
            'is_read', 'created_at', 'read_at'
        ]
        read_only_fields = ['id', 'created_at', 'read_at']


class NotificationPreferenceSerializer(serializers.ModelSerializer):
    """Notification preference serializer."""
    class Meta:
        model = NotificationPreference
        fields = [
            'new_uploads', 'comments', 'replies', 'likes',
            'subscriptions', 'mentions', 'email_notifications',
            'push_notifications'
        ]
