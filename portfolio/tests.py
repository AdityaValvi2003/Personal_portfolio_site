from django.test import TestCase
from django.urls import reverse

from .models import AboutSection, ContactMessage, Project, Technology


class PortfolioViewTests(TestCase):
    def setUp(self):
        about = AboutSection.objects.create(
            full_name="Adyaa Sharma",
            hero_headline="Full-Stack Django Developer",
            intro_text="I build clean, scalable digital experiences.",
            bio="A passionate developer building useful products with thoughtful UX.",
            email="adyaa@example.com",
            typing_roles="Django Developer,Frontend Builder,Problem Solver",
        )
        technology = Technology.objects.create(name="Django")
        project = Project.objects.create(
            title="Portfolio Platform",
            summary="A dynamic portfolio website.",
            description="Full project description.",
        )
        project.technologies.add(technology)
        self.about = about

    def test_homepage_renders(self):
        response = self.client.get(reverse("portfolio:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Adyaa Sharma")
        self.assertContains(response, "Portfolio Platform")

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse("portfolio:home"),
            {
                "name": "Visitor",
                "email": "visitor@example.com",
                "subject": "Project Inquiry",
                "message": "Let's work together.",
                "website": "",
            },
        )

        self.assertRedirects(response, f"{reverse('portfolio:home')}#contact")
        self.assertEqual(ContactMessage.objects.count(), 1)
