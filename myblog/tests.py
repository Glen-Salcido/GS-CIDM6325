from django.test import TestCase
from django.urls import reverse


class BlogIndexViewTests(TestCase):
	def test_blog_index_no_posts(self):
		"""If no posts exist the index shows the no-posts message and returns 200."""
		resp = self.client.get(reverse("myblog:blog-index"))
		self.assertEqual(resp.status_code, 200)
		self.assertContains(resp, "No posts published yet.")

