from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
           model = Post
           fields = ['title', 'slug', 'excerpt', 'body_markdown', 'is_published', 'author']
