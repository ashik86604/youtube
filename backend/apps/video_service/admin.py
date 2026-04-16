from django.contrib import admin
from .models import Video, Category, VideoTag, Like, WatchHistory, Shorts

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(VideoTag)
class VideoTagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'channel', 'status', 'views', 'created_at']
    list_filter = ['status', 'created_at', 'category']
    search_fields = ['title', 'description']
    readonly_fields = ['views', 'likes', 'dislikes', 'comment_count']

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'like_type', 'created_at']
    list_filter = ['like_type', 'created_at']
    search_fields = ['user__user__username']

@admin.register(WatchHistory)
class WatchHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'video', 'last_watched']
    list_filter = ['completed', 'last_watched']
    search_fields = ['user__user__username', 'video__title']

@admin.register(Shorts)
class ShortsAdmin(admin.ModelAdmin):
    list_display = ['title', 'channel', 'status', 'views', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['title']
