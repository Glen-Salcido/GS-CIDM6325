from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.blog_index, name='blog_index'),
    path('list/', views.BlogPostListView.as_view(), name='blog_list'),
    path('post/<int:pk>/', views.blog_index, name='post_detail'),
    path('post/<int:pk>/detail/', views.BlogPostDetailView.as_view(), name='post_detail_cbv'),
    path('post/new/', views.post_create, name='post_create'),
    path('post/new/cbv/', views.BlogPostCreateView.as_view(), name='post_create_cbv'),
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    re_path(r'^post/slug/(?P<slug>[-\w]+)/$', views.post_by_slug, name='post_by_slug'),
]
