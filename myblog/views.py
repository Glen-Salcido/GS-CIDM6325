from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import PostForm, RegisterForm
def register(request):
    """User registration view."""
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})
from .models import Post
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

def is_staff(user):
    """Check if user is staff or superuser."""
    return user.is_staff or user.is_superuser

def blog_index(request):
    """
    List all published blog posts.
    
    HTTP Flow:
    Browser → GET /blog/ → URL router → this view → query published posts → 
    render blog_index.html template → HTML response → Browser
    """
    posts = Post.objects.filter(is_published=True, published_at__lte=timezone.now()).order_by("-published_at")
    logger.info(f"GET {request.path} 200 - Listed {posts.count()} posts")
    return render(request, "myblog/blog_index.html", {"posts": posts})

def post_detail(request, slug):
    """
    Display a single published blog post by slug.
    
    HTTP Flow:
    Browser → GET /blog/<slug>/ → URL router extracts slug → this view → 
    query post by slug → render post_detail.html → HTML response → Browser
    """
    post = get_object_or_404(Post, slug=slug, is_published=True, published_at__lte=timezone.now())
    logger.info(f"GET {request.path} 200 - Viewed post: {post.title}")
    return render(request, "myblog/post_detail.html", {"post": post})

def post_create(request):
    """
    Create a new blog post (staff only).
    
    HTTP Flow:
    Browser → GET /blog/create/ → form page OR
    Browser → POST /blog/create/ with form data → validate → save post → redirect /blog/
    """
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user if request.user.is_authenticated else None
            if post.is_published and not post.published_at:
                post.published_at = timezone.now()
            post.save()
            logger.info(f"POST {request.path} 200 - Created post: {post.slug} by {request.user}")
            return redirect("myblog:blog-index")
    else:
        form = PostForm()
    logger.info(f"GET {request.path} 200 - Post creation form")
    return render(request, "myblog/post_form.html", {"form": form})

@login_required
@user_passes_test(is_staff)
def post_edit(request, slug):
    """
    Edit an existing blog post (staff only).
    
    HTTP Flow:
    Browser → GET /blog/<slug>/edit/ → check auth → render form with existing data OR
    Browser → POST /blog/<slug>/edit/ with updated data → validate → save → redirect post detail
    """
    post = get_object_or_404(Post, slug=slug)
    
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            updated_post = form.save(commit=False)
            if updated_post.is_published and not updated_post.published_at:
                updated_post.published_at = timezone.now()
            updated_post.save()
            logger.info(f"POST {request.path} 200 - Updated post: {post.slug} by {request.user}")
            return redirect("myblog:post-detail", slug=post.slug)
    else:
        form = PostForm(instance=post)
    
    logger.info(f"GET {request.path} 200 - Edit form for post: {post.slug}")
    return render(request, "myblog/post_form.html", {"form": form, "post": post})

@login_required
@user_passes_test(is_staff)
def post_delete(request, slug):
    """
    Delete a blog post (staff only).
    
    HTTP Flow:
    Browser → GET /blog/<slug>/delete/ → check auth → render confirmation page OR
    Browser → POST /blog/<slug>/delete/ → delete post → redirect /blog/
    """
    post = get_object_or_404(Post, slug=slug)
    # Role-based permission: only staff or superuser can delete
    if not request.user.is_staff and not request.user.is_superuser:
        logger.warning(f"DELETE attempt denied for {post.slug} by {request.user}")
        return redirect("login")

    if request.method == "POST":
        logger.info(f"POST {request.path} 200 - Deleted post: {post.slug} by {request.user}")
        post.delete()
        return redirect("myblog:blog-index")

    logger.info(f"GET {request.path} 200 - Delete confirmation for post: {post.slug}")
    return render(request, "myblog/post_confirm_delete.html", {"post": post})
