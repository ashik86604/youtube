from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, Channel, Subscription


class UserSerializer(serializers.ModelSerializer):
    """User serializer."""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class UserProfileSerializer(serializers.ModelSerializer):
    """User profile serializer."""
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'id', 'user', 'bio', 'avatar', 'cover_image',
            'total_views', 'total_subscribers', 'total_videos',
            'is_verified', 'is_creator', 'allow_comments',
            'allow_messages', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'total_views', 'total_subscribers', 'total_videos', 'created_at', 'updated_at']


class ChannelSerializer(serializers.ModelSerializer):
    """Channel serializer."""
    creator = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = Channel
        fields = [
            'id', 'creator', 'name', 'slug', 'description',
            'avatar', 'cover_image', 'is_monetized', 'is_brand_account',
            'subscriber_count', 'video_count', 'total_views',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'slug', 'subscriber_count', 'video_count', 'total_views', 'created_at', 'updated_at']


class ChannelDetailSerializer(ChannelSerializer):
    """Detailed channel serializer with creator info."""
    class Meta(ChannelSerializer.Meta):
        pass


class SubscriptionSerializer(serializers.ModelSerializer):
    """Subscription serializer."""
    channel = ChannelSerializer(read_only=True)
    
    class Meta:
        model = Subscription
        fields = ['id', 'channel', 'notification_enabled', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class SignupSerializer(serializers.Serializer):
    """Signup serializer."""
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=30, required=False)
    last_name = serializers.CharField(max_length=150, required=False)
    
    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists.")
        return value
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        UserProfile.objects.create(user=user)
        return user


class LoginSerializer(serializers.Serializer):
    """Login serializer."""
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
