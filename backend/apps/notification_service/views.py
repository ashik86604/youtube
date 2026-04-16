from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

from .models import Notification, NotificationPreference
from .serializers import NotificationSerializer, NotificationPreferenceSerializer


class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """Notification viewset."""
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user.profile)
    
    @action(detail=False, methods=['get'])
    def unread(self, request):
        """Get unread notifications."""
        notifications = Notification.objects.filter(
            recipient=request.user.profile,
            is_read=False
        ).order_by('-created_at')
        
        serializer = self.get_serializer(notifications, many=True)
        return Response({
            'unread_count': notifications.count(),
            'notifications': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark notification as read."""
        try:
            notification = self.get_object()
            if notification.recipient.user != request.user:
                return Response(
                    {'error': 'You cannot mark other users\' notifications'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            notification.is_read = True
            notification.read_at = timezone.now()
            notification.save()
            
            return Response(
                self.get_serializer(notification).data,
                status=status.HTTP_200_OK
            )
        except Notification.DoesNotExist:
            return Response(
                {'error': 'Notification not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['post'])
    def mark_all_as_read(self, request):
        """Mark all notifications as read."""
        notifications = Notification.objects.filter(
            recipient=request.user.profile,
            is_read=False
        )
        count = notifications.update(is_read=True, read_at=timezone.now())
        
        return Response({
            'message': f'{count} notifications marked as read',
            'count': count
        })
    
    @action(detail=True, methods=['delete'])
    def delete_notification(self, request, pk=None):
        """Delete a notification."""
        try:
            notification = self.get_object()
            if notification.recipient.user != request.user:
                return Response(
                    {'error': 'You cannot delete other users\' notifications'},
                    status=status.HTTP_403_FORBIDDEN
                )
            notification.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Notification.DoesNotExist:
            return Response(
                {'error': 'Notification not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['post'])
    def clear_all(self, request):
        """Clear all notifications."""
        Notification.objects.filter(recipient=request.user.profile).delete()
        return Response({'message': 'All notifications cleared'})


class NotificationPreferenceViewSet(viewsets.ViewSet):
    """Notification preference viewset."""
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def preferences(self, request):
        """Get user's notification preferences."""
        pref, created = NotificationPreference.objects.get_or_create(
            user=request.user.profile
        )
        serializer = NotificationPreferenceSerializer(pref)
        return Response(serializer.data)
    
    @action(detail=False, methods=['put'])
    def update_preferences(self, request):
        """Update user's notification preferences."""
        pref, created = NotificationPreference.objects.get_or_create(
            user=request.user.profile
        )
        
        serializer = NotificationPreferenceSerializer(pref, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
