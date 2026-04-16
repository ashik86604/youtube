from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.contenttypes.models import ContentType

from apps.video_service.models import Video
from .models import Comment, CommentLike
from .serializers import CommentSerializer, CommentCreateSerializer


class CommentViewSet(viewsets.ModelViewSet):
    """Comment viewset."""
    queryset = Comment.objects.filter(parent_comment=None).order_by('-created_at')
    serializer_class = CommentSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        video_id = self.request.query_params.get('video_id')
        if video_id:
            # Get top-level comments for the video
            return Comment.objects.filter(
                video_id=video_id,
                parent_comment=None
            ).order_by('-created_at')
        return super().get_queryset()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return CommentCreateSerializer
        return CommentSerializer
    
    def create(self, request, *args, **kwargs):
        """Create a new comment."""
        if not request.user.is_authenticated:
            return Response(
                {'error': 'Authentication required'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        video_id = request.data.get('video_id')
        if not video_id:
            return Response(
                {'error': 'video_id required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            video = Video.objects.get(id=video_id)
        except Video.DoesNotExist:
            return Response(
                {'error': 'Video not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            comment = serializer.save(
                video=video,
                author=request.user.profile
            )
            
            # Update reply count on parent comment
            if comment.parent_comment:
                comment.parent_comment.reply_count += 1
                comment.parent_comment.save()
            
            video.comment_count += 1
            video.save()
            
            return Response(
                CommentSerializer(comment).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def update(self, request, *args, **kwargs):
        """Update a comment (only by author)."""
        comment = self.get_object()
        
        if comment.author.user != request.user:
            return Response(
                {'error': 'You can only edit your own comments'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete a comment (only by author)."""
        comment = self.get_object()
        
        if comment.author.user != request.user:
            return Response(
                {'error': 'You can only delete your own comments'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Update counts
        if comment.parent_comment:
            comment.parent_comment.reply_count = max(0, comment.parent_comment.reply_count - 1)
            comment.parent_comment.save()
        
        comment.video.comment_count = max(0, comment.video.comment_count - 1)
        comment.video.save()
        
        return super().destroy(request, *args, **kwargs)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        """Like a comment."""
        try:
            comment = self.get_object()
            like_type = request.data.get('like_type', 'like')
            
            like_obj, created = CommentLike.objects.get_or_create(
                comment=comment,
                user=request.user.profile,
                defaults={'like_type': like_type}
            )
            
            if not created:
                old_type = like_obj.like_type
                like_obj.like_type = like_type
                like_obj.save()
                
                if old_type == 'like':
                    comment.likes = max(0, comment.likes - 1)
                else:
                    comment.dislikes = max(0, comment.dislikes - 1)
            
            if like_type == 'like':
                comment.likes += 1
            else:
                comment.dislikes += 1
            
            comment.save()
            return Response({'message': f'Comment {like_type}d'})
        except Comment.DoesNotExist:
            return Response(
                {'error': 'Comment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def unlike(self, request, pk=None):
        """Unlike a comment."""
        try:
            comment = self.get_object()
            like_obj = CommentLike.objects.filter(
                comment=comment,
                user=request.user.profile
            ).first()
            
            if like_obj:
                like_type = like_obj.like_type
                like_obj.delete()
                
                if like_type == 'like':
                    comment.likes = max(0, comment.likes - 1)
                else:
                    comment.dislikes = max(0, comment.dislikes - 1)
                
                comment.save()
                return Response({'message': 'Like removed'})
            
            return Response(
                {'error': 'No like found'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Comment.DoesNotExist:
            return Response(
                {'error': 'Comment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['get'])
    def replies(self, request, pk=None):
        """Get replies to a comment."""
        try:
            comment = self.get_object()
            replies = comment.replies.all().order_by('-created_at')
            serializer = self.get_serializer(replies, many=True)
            return Response({
                'count': replies.count(),
                'replies': serializer.data
            })
        except Comment.DoesNotExist:
            return Response(
                {'error': 'Comment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
