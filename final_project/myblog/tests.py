from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post
from django.utils import timezone

User = get_user_model()


class PostModelTests(TestCase):
    """Test the Post model."""

    def setUp(self):
        self.post = Post.objects.create(
            title="Test Post",
            excerpt="Test excerpt",
            body_markdown="Test body content",
            is_published=True,
            published_at=timezone.now(),
        )

    def test_post_str(self):
        """Test string representation of Post."""
        self.assertEqual(str(self.post), "Test Post")

    def test_slug_auto_generated(self):
        """Test that slug is auto-generated from title."""
        self.assertEqual(self.post.slug, "test-post")

    def test_slug_uniqueness(self):
        """Test that slug must be unique."""
        with self.assertRaises(Exception):
            Post.objects.create(
                title="Test Post",
                excerpt="Another one",
                body_markdown="Different body",
                is_published=True,
            )

    def test_published_at_auto_set(self):
        """Test that published_at is auto-set when is_published=True."""
        post = Post.objects.create(
            title="Auto Publish Test",
            excerpt="Test",
            body_markdown="Test",
            is_published=True,
        )
        self.assertIsNotNone(post.published_at)


class BlogIndexViewTests(TestCase):
    """Test the blog index view."""

    def setUp(self):
        self.client = Client()
        self.published_post = Post.objects.create(
            title="Published Post",
            excerpt="This is published",
            body_markdown="Published content",
            is_published=True,
            published_at=timezone.now(),
        )
        self.unpublished_post = Post.objects.create(
            title="Unpublished Post",
            excerpt="This is not published",
            body_markdown="Unpublished content",
            is_published=False,
        )

    def test_index_status_code(self):
        """Test that index returns 200."""
        response = self.client.get(reverse("myblog:blog-index"))
        self.assertEqual(response.status_code, 200)

    def test_index_shows_published_only(self):
        """Test that only published posts are shown."""
        response = self.client.get(reverse("myblog:blog-index"))
        self.assertContains(response, "Published Post")
        self.assertNotContains(response, "Unpublished Post")

    def test_index_template_used(self):
        """Test that correct template is used."""
        response = self.client.get(reverse("myblog:blog-index"))
        self.assertTemplateUsed(response, "myblog/blog_index.html")


class PostDetailViewTests(TestCase):
    """Test the post detail view."""

    def setUp(self):
        self.client = Client()
        self.published_post = Post.objects.create(
            title="Detail Post",
            excerpt="Detail excerpt",
            body_markdown="Detail content",
            is_published=True,
            published_at=timezone.now(),
        )
        self.unpublished_post = Post.objects.create(
            title="Hidden Post",
            excerpt="Hidden excerpt",
            body_markdown="Hidden content",
            is_published=False,
        )

    def test_detail_status_code(self):
        """Test that detail page returns 200."""
        response = self.client.get(
            reverse("myblog:post-detail", args=[self.published_post.slug])
        )
        self.assertEqual(response.status_code, 200)

    def test_detail_shows_post_content(self):
        """Test that post content is displayed."""
        response = self.client.get(
            reverse("myblog:post-detail", args=[self.published_post.slug])
        )
        self.assertContains(response, "Detail Post")
        self.assertContains(response, "Detail excerpt")

    def test_unpublished_post_404(self):
        """Test that unpublished posts return 404."""
        response = self.client.get(
            reverse("myblog:post-detail", args=[self.unpublished_post.slug])
        )
        self.assertEqual(response.status_code, 404)

    def test_detail_template_used(self):
        """Test that correct template is used."""
        response = self.client.get(
            reverse("myblog:post-detail", args=[self.published_post.slug])
        )
        self.assertTemplateUsed(response, "myblog/post_detail.html")


class PostCreateViewTests(TestCase):
    """Test the post create view."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            username="staff", password="staffpass", is_staff=True
        )
        self.regular_user = User.objects.create_user(
            username="regular", password="regularpass"
        )

    def test_create_get_status_code(self):
        """Test that create form page returns 200."""
        self.client.login(username="staff", password="staffpass")
        response = self.client.get(reverse("myblog:post-create"))
        self.assertEqual(response.status_code, 200)

    def test_create_requires_login(self):
        """Test that non-logged-in users are redirected."""
        response = self.client.get(reverse("myblog:post-create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login", response.url)

    def test_create_requires_staff(self):
        """Test that non-staff users are redirected."""
        self.client.login(username="regular", password="regularpass")
        response = self.client.get(reverse("myblog:post-create"))
        self.assertEqual(response.status_code, 302)

    def test_create_post_success(self):
        """Test creating a post successfully."""
        self.client.login(username="staff", password="staffpass")
        response = self.client.post(
            reverse("myblog:post-create"),
            {
                "title": "New Post",
                "excerpt": "New excerpt",
                "body_markdown": "New body",
                "is_published": True,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Post.objects.filter(title="New Post").exists())


class PostEditViewTests(TestCase):
    """Test the post edit view."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            username="staff", password="staffpass", is_staff=True
        )
        self.post = Post.objects.create(
            title="Original Title",
            excerpt="Original excerpt",
            body_markdown="Original body",
            is_published=False,
            author=self.staff_user,
        )

    def test_edit_get_status_code(self):
        """Test that edit form page returns 200."""
        self.client.login(username="staff", password="staffpass")
        response = self.client.get(reverse("myblog:post-edit", args=[self.post.slug]))
        self.assertEqual(response.status_code, 200)

    def test_edit_requires_staff(self):
        """Test that non-staff users are redirected."""
        response = self.client.get(reverse("myblog:post-edit", args=[self.post.slug]))
        self.assertEqual(response.status_code, 302)

    def test_edit_post_success(self):
        """Test editing a post successfully."""
        self.client.login(username="staff", password="staffpass")
        response = self.client.post(
            reverse("myblog:post-edit", args=[self.post.slug]),
            {
                "title": "Updated Title",
                "excerpt": "Updated excerpt",
                "body_markdown": "Updated body",
                "is_published": True,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated Title")


class PostDeleteViewTests(TestCase):
    """Test the post delete view."""

    def setUp(self):
        self.client = Client()
        self.staff_user = User.objects.create_user(
            username="staff", password="staffpass", is_staff=True
        )
        self.post = Post.objects.create(
            title="Post to Delete",
            excerpt="Delete this",
            body_markdown="Delete this content",
            is_published=True,
            author=self.staff_user,
        )

    def test_delete_get_status_code(self):
        """Test that delete confirmation page returns 200."""
        self.client.login(username="staff", password="staffpass")
        response = self.client.get(reverse("myblog:post-delete", args=[self.post.slug]))
        self.assertEqual(response.status_code, 200)

    def test_delete_requires_staff(self):
        """Test that non-staff users are redirected."""
        response = self.client.get(reverse("myblog:post-delete", args=[self.post.slug]))
        self.assertEqual(response.status_code, 302)

    def test_delete_post_success(self):
        """Test deleting a post successfully."""
        self.client.login(username="staff", password="staffpass")
        post_id = self.post.id
        response = self.client.post(reverse("myblog:post-delete", args=[self.post.slug]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Post.objects.filter(id=post_id).exists())

