import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import FormView

from .forms import ContactMessageForm
from .models import AboutSection, Certificate, Project, Skill, Technology

logger = logging.getLogger(__name__)


class PortfolioView(FormView):
    form_class = ContactMessageForm
    template_name = "portfolio/index.html"

    def get_success_url(self):
        return f"{reverse_lazy('portfolio:home')}#contact"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        about = AboutSection.objects.filter(is_active=True).first() or AboutSection.objects.first()
        projects = Project.objects.prefetch_related("technologies")
        certificates = Certificate.objects.all()
        skills = Skill.objects.all()
        technologies = Technology.objects.filter(projects__isnull=False).distinct()

        grouped_skills = {}
        for skill in skills:
            grouped_skills.setdefault(skill.get_category_display(), []).append(skill)

        context.update(
            {
                "about": about,
                "projects": projects,
                "certificates": certificates,
                "skills": skills,
                "grouped_skills": grouped_skills,
                "technologies": technologies,
            }
        )
        return context

    def form_valid(self, form):
        contact_message = form.save()
        self._send_notification_email(contact_message)
        messages.success(self.request, "Thanks for reaching out. Your message has been saved successfully.")
        return super().form_valid(form)

    def _send_notification_email(self, contact_message):
        notification_email = getattr(settings, "CONTACT_NOTIFICATION_EMAIL", "")
        if not notification_email:
            return

        try:
            send_mail(
                subject=f"New portfolio inquiry: {contact_message.subject}",
                message=(
                    f"From: {contact_message.name} <{contact_message.email}>\n\n"
                    f"{contact_message.message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[notification_email],
                fail_silently=False,
            )
        except Exception as exc:  # pragma: no cover - defensive logging for optional email sending
            logger.warning("Portfolio notification email failed: %s", exc)
