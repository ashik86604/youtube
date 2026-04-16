from django.contrib import admin
from .models import Comment, CommentLike

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'video', 'likes', 'created_at']
    list_filter = ['created_at']
    search_fields = ['author__user__username', 'video__title', 'text']
    readonly_fields = ['likes', 'dislikes', 'reply_count']

@admin.register(CommentLike)
class CommentLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'like_type', 'created_at']
    list_filter = ['like_type', 'created_at']
    search_fields = ['user__user__username', 'comment__text']
