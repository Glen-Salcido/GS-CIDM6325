from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm
from django.views.decorators.cache import cache_page
from django.views.generic import ListView, DetailView, FormView
from django.urls import reverse_lazy

@cache_page(60 * 5)  # Cache blog index for 5 minutes
def blog_index(request):
    search = request.GET.get('search', '')
    posts = Post.objects.filter(is_published=True).order_by('-published_at')
    if search:
        posts = posts.filter(excerpt__icontains=search)
    return render(request, 'myblog/blog_index.html', {'posts': posts})

class BlogPostListView(ListView):
    model = Post
    template_name = 'myblog/blog_list.html'
    context_object_name = 'posts'
    paginate_by = 10

class BlogPostDetailView(DetailView):
    model = Post
    template_name = 'myblog/post_detail.html'
    context_object_name = 'post'

@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog_index')
    else:
        form = PostForm()
    return render(request, 'myblog/post_form.html', {'form': form})

@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'myblog/post_form.html', {'form': form, 'post': post})

def post_by_slug(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'myblog/post_detail.html', {'post': post})

class BlogPostCreateView(FormView):
    template_name = 'myblog/post_form.html'
    form_class = PostForm
    success_url = reverse_lazy('blog_index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
