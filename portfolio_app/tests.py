import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import ContactMessage, Hero, Project, SocialLink

TINY_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\nIDATx\x9cc\x00\x01\x00"
    b"\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82"
)


class PortfolioViewsTests(TestCase):
    """Tests for portfolio home, contact form, and project detail views."""

    def setUp(self):
        self.temp_media = tempfile.TemporaryDirectory()
        self.override = override_settings(MEDIA_ROOT=self.temp_media.name)
        self.override.enable()

    def tearDown(self):
        self.override.disable()
        self.temp_media.cleanup()

    def test_home_page_renders_hero_image_and_socials(self):
        Hero.objects.create(
            greeting="Hi",
            name="Urvish Patel",
            profession="Python Developer",
            short_description="Backend developer",
            profile_image=SimpleUploadedFile("avatar.png", TINY_PNG, content_type="image/png"),
        )
        SocialLink.objects.create(
            platform="GitHub",
            icon="fab fa-github",
            url="https://github.com/Urvish1706",
        )

        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "/media/hero/avatar")
        self.assertContains(response, 'aria-label="GitHub"')
        self.assertContains(response, "urvishpatel008@gmail.com")
        self.assertNotContains(response, "Happy Clients")

    def test_contact_form_valid_post_saves_and_redirects(self):
        response = self.client.post(
            reverse("home"),
            data={
                "name": "Test User",
                "email": "test@example.com",
                "subject": "Hello",
                "message": "Testing contact form.",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(response, "Thank you! Your message has been sent successfully.")

    def test_contact_form_invalid_post_does_not_save(self):
        response = self.client.post(
            reverse("home"),
            data={"name": "", "email": "not-an-email", "subject": "", "message": ""},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_project_detail_hides_empty_github_and_handles_missing_slug(self):
        project = Project.objects.create(
            title="Demo App",
            slug="demo-app",
            category="Django",
            image=SimpleUploadedFile("proj.png", TINY_PNG, content_type="image/png"),
            short_description="Short desc",
            description="Long desc",
            technologies="Python, Django",
            github="",
            live_demo="",
        )

        response = self.client.get(reverse("project_detail", kwargs={"slug": project.slug}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Demo App")
        self.assertContains(response, '<span class="badge mb-0">Python</span>', html=True)
        self.assertContains(response, '<span class="badge mb-0">Django</span>', html=True)
        self.assertNotContains(response, ">\n\nGitHub")
        self.assertContains(response, "Back to Projects")

        not_found = self.client.get(reverse("project_detail", kwargs={"slug": "missing-slug"}))
        self.assertEqual(not_found.status_code, 404)
