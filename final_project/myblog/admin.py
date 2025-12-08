from django.contrib import admin
from .models import Post
from .models import Comment

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("post", "author", "created_at", "approved")
    list_filter = ("approved", "created_at", "author")
    search_fields = ("body", "author")
    ordering = ("-created_at",)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "published_at", "created_at", "updated_at")
    list_filter = ("is_published", "published_at", "created_at", "updated_at")
    search_fields = ("title", "excerpt", "body_markdown")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "published_at"
    ordering = ("-published_at",)
