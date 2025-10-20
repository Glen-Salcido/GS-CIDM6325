from django.views.generic import ListView, DetailView
from .models import Post


class BlogIndexView(ListView):
	model = Post
	template_name = "myblog/blog_index.html"
	context_object_name = "posts"
	paginate_by = 10

	def get_queryset(self):
		return Post.objects.filter(is_published=True).order_by("-published_at")


class PostDetailView(DetailView):
	model = Post
	template_name = "myblog/post_detail.html"
	context_object_name = "post"
	slug_field = "slug"
	slug_url_kwarg = "slug"
