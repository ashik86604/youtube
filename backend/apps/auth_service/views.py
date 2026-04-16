from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.utils.text import slugify

from .models import UserProfile, Channel, Subscription
from .serializers import (
    UserProfileSerializer, ChannelSerializer, SubscriptionSerializer,
    SignupSerializer, LoginSerializer
)


class AuthViewSet(viewsets.ViewSet):
    """Authentication endpoints."""
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['post'])
    def signup(self, request):
        """User signup endpoint."""
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # Create token for the new user
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'access_token': token.key,
                'message': 'Signup successful! You can now login.'
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'])
    def login(self, request):
        """User login endpoint."""
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data.get('username')
            password = serializer.validated_data.get('password')
            user = authenticate(username=username, password=password)
            
            if user:
                token, created = Token.objects.get_or_create(user=user)
                return Response({
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'access_token': token.key,
                    'user': UserProfileSerializer(user.profile).data if hasattr(user, 'profile') else None,
                }, status=status.HTTP_200_OK)
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        """User logout endpoint."""
        return Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)


class UserProfileViewSet(viewsets.ModelViewSet):
    """User profile viewset."""
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['user__username', 'user__email']
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile."""
        serializer = self.get_serializer(request.user.profile)
        return Response(serializer.data)
    
    @action(detail=False, methods=['put'])
    def update_profile(self, request):
        """Update current user profile."""
        profile = request.user.profile
        serializer = self.get_serializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def public_profile(self, request, pk=None):
        """Get public user profile (limited info)."""
        try:
            profile = UserProfile.objects.get(pk=pk)
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        except UserProfile.DoesNotExist:
            return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)


class ChannelViewSet(viewsets.ModelViewSet):
    """Channel viewset."""
    queryset = Channel.objects.all()
    serializer_class = ChannelSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']
    
    @action(detail=False, methods=['post'])
    def create_channel(self, request):
        """Create a channel for the authenticated user."""
        if hasattr(request.user, 'profile') and hasattr(request.user.profile, 'channel'):
            return Response(
                {'error': 'User already has a channel'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        channel_data = {
            'name': request.data.get('name'),
            'description': request.data.get('description', ''),
            'slug': slugify(request.data.get('name', 'channel')),
        }
        
        profile = request.user.profile
        channel = Channel.objects.create(creator=profile, **channel_data)
        profile.is_creator = True
        profile.save()
        
        serializer = self.get_serializer(channel)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['get'])
    def subscribers(self, request, slug=None):
        """Get channel subscribers."""
        try:
            channel = self.get_object()
            subscriptions = Subscription.objects.filter(channel=channel)
            serializer = SubscriptionSerializer(subscriptions, many=True)
            return Response({
                'count': subscriptions.count(),
                'subscribers': serializer.data
            })
        except Channel.DoesNotExist:
            return Response({'error': 'Channel not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def my_channel(self, request):
        """Get authenticated user's channel."""
        try:
            channel = request.user.profile.channel
            serializer = self.get_serializer(channel)
            return Response(serializer.data)
        except Channel.DoesNotExist:
            return Response(
                {'error': 'User does not have a channel'},
                status=status.HTTP_404_NOT_FOUND
            )


class SubscriptionViewSet(viewsets.ModelViewSet):
    """Subscription viewset."""
    queryset = Subscription.objects.all()
    serializer_class = SubscriptionSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def my_subscriptions(self, request):
        """Get user's subscriptions."""
        subscriptions = Subscription.objects.filter(subscriber=request.user.profile)
        serializer = self.get_serializer(subscriptions, many=True)
        return Response({
            'count': subscriptions.count(),
            'subscriptions': serializer.data
        })
    
    @action(detail=False, methods=['post'])
    def subscribe(self, request):
        """Subscribe to a channel."""
        channel_id = request.data.get('channel_id')
        try:
            channel = Channel.objects.get(id=channel_id)
            subscription, created = Subscription.objects.get_or_create(
                subscriber=request.user.profile,
                channel=channel
            )
            if created:
                channel.subscriber_count += 1
                channel.save()
                return Response(
                    {'message': 'Subscribed successfully'},
                    status=status.HTTP_201_CREATED
                )
            return Response(
                {'message': 'Already subscribed'},
                status=status.HTTP_200_OK
            )
        except Channel.DoesNotExist:
            return Response({'error': 'Channel not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def unsubscribe(self, request):
        """Unsubscribe from a channel."""
        channel_id = request.data.get('channel_id')
        try:
            channel = Channel.objects.get(id=channel_id)
            subscription = Subscription.objects.filter(
                subscriber=request.user.profile,
                channel=channel
            ).first()
            if subscription:
                subscription.delete()
                channel.subscriber_count = max(0, channel.subscriber_count - 1)
                channel.save()
                return Response({'message': 'Unsubscribed successfully'})
            return Response(
                {'error': 'Not subscribed to this channel'},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Channel.DoesNotExist:
            return Response({'error': 'Channel not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def is_subscribed(self, request):
        """Check if user is subscribed to a channel."""
        channel_id = request.query_params.get('channel_id')
        if not channel_id:
            return Response({'error': 'channel_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        is_subscribed = Subscription.objects.filter(
            subscriber=request.user.profile,
            channel_id=channel_id
        ).exists()
        return Response({'is_subscribed': is_subscribed})
