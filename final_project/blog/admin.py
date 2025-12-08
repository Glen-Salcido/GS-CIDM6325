from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_at', 'is_published')
    search_fields = ('title', 'author__username', 'excerpt')
    list_filter = ('is_published', 'published_at', 'author')
