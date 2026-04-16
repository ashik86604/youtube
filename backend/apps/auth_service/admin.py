from django.contrib import admin
from .models import UserProfile, Channel, Subscription

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_creator', 'total_subscribers', 'created_at']
    search_fields = ['user__username', 'user__email']
    list_filter = ['is_creator', 'is_verified', 'created_at']

@admin.register(Channel)
class ChannelAdmin(admin.ModelAdmin):
    list_display = ['name', 'creator', 'subscriber_count', 'video_count', 'created_at']
    search_fields = ['name', 'slug']
    list_filter = ['is_monetized', 'created_at']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['subscriber', 'channel', 'created_at']
    list_filter = ['created_at']
    search_fields = ['subscriber__user__username', 'channel__name']
