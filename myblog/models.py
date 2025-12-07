from django.db import models
from django.urls import reverse


class Post(models.Model):
	"""Minimal Post model for the blog index.

	Fields chosen to satisfy the brief: title, slug, excerpt, body_markdown,
	published_at, is_published.
	"""

	title = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True)
	excerpt = models.TextField(blank=True)
	body_markdown = models.TextField(blank=True)
	image = models.ImageField(upload_to='post_images/', blank=True, null=True)
	published_at = models.DateTimeField(null=True, blank=True)
	is_published = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-published_at", "-created_at"]

	def __str__(self):
		return self.title

	def get_absolute_url(self):
		return reverse("myblog:post-detail", kwargs={"slug": self.slug})

class Comment(models.Model):
	post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
	author = models.CharField(max_length=100)
	body = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)
	approved = models.BooleanField(default=False)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"Comment by {self.author} on {self.post.title}"
