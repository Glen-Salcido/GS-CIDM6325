from django import forms
from .models import Post


from django.contrib.auth.forms import UserCreationForm

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "excerpt", "body_markdown", "is_published", "image"]
        widgets = {
            "body_markdown": forms.Textarea(attrs={"rows": 10, "cols": 80}),
        }

class RegisterForm(UserCreationForm):
    pass