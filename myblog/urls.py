from django.urls import path
from .views import BlogIndexView, PostDetailView

app_name = "myblog"

urlpatterns = [
    path("blog/", BlogIndexView.as_view(), name="blog-index"),
    path("blog/<slug:slug>/", PostDetailView.as_view(), name="post-detail"),
]
