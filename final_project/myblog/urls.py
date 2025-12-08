from django.urls import path
from . import views

app_name = "myblog"

urlpatterns = [
    path("", views.blog_index, name="blog-index"),
    path("posts/", views.blog_index, name="posts-index"),
    path("blog/", views.blog_index, name="blog-index-alt"),
    path("blog/create/", views.post_create, name="post-create"),
    path("blog/<slug:slug>/", views.post_detail, name="post-detail"),
    path("blog/<slug:slug>/edit/", views.post_edit, name="post-edit"),
    path("blog/<slug:slug>/delete/", views.post_delete, name="post-delete"),
    path("register/", views.register, name="register"),
]
