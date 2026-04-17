import base64
import mimetypes

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.text import slugify


def generate_unique_slug(model_class, value, instance_pk=None, slug_field="slug"):
    base_slug = slugify(value) or "item"
    candidate = base_slug
    suffix = 1

    while model_class.objects.filter(**{slug_field: candidate}).exclude(pk=instance_pk).exists():
        suffix += 1
        candidate = f"{base_slug}-{suffix}"

    return candidate


def uploaded_image_to_data_uri(image_field):
    if not image_field or getattr(image_field, "_committed", True):
        return ""

    file_obj = getattr(image_field, "file", image_field)
    if hasattr(file_obj, "seek"):
        file_obj.seek(0)
    content = file_obj.read()
    if not content:
        return ""

    if isinstance(content, str):
        content = content.encode("utf-8")

    mime_type = getattr(file_obj, "content_type", None)
    if not mime_type:
        mime_type = mimetypes.guess_type(getattr(image_field, "name", ""))[0] or "application/octet-stream"

    encoded = base64.b64encode(content).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Technology(TimeStampedModel):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "technologies"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.slug = generate_unique_slug(Technology, self.name, self.pk)
        super().save(*args, **kwargs)


class Skill(TimeStampedModel):
    class Category(models.TextChoices):
        FRONTEND = "frontend", "Frontend"
        BACKEND = "backend", "Backend"
        DATABASE = "database", "Database"
        DEVOPS = "devops", "DevOps"
        TOOLS = "tools", "Tools"
        OTHER = "other", "Other"

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.OTHER)
    description = models.CharField(max_length=255, blank=True)
    proficiency = models.PositiveSmallIntegerField(
        default=75,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        help_text="Proficiency percentage shown on the frontend.",
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class Project(TimeStampedModel):
    title = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    summary = models.CharField(max_length=220)
    description = models.TextField()
    featured_image = models.ImageField(upload_to="projects/", blank=True, null=True)
    featured_image_data = models.TextField(blank=True, editable=False)
    technologies = models.ManyToManyField(Technology, related_name="projects", blank=True)
    live_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    case_study_url = models.URLField(blank=True)
    completed_on = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-completed_on", "-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.slug = generate_unique_slug(Project, self.title, self.pk)
        embedded_image = uploaded_image_to_data_uri(self.featured_image)
        if embedded_image:
            self.featured_image_data = embedded_image
            self.featured_image = None
        super().save(*args, **kwargs)

    @property
    def featured_image_src(self):
        if self.featured_image_data:
            return self.featured_image_data
        if self.featured_image:
            return self.featured_image.url
        return ""


class Certificate(TimeStampedModel):
    title = models.CharField(max_length=160)
    issuer = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    issue_date = models.DateField()
    credential_id = models.CharField(max_length=120, blank=True)
    credential_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="certificates/", blank=True, null=True)
    image_data = models.TextField(blank=True, editable=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-issue_date", "title"]

    def __str__(self):
        return f"{self.title} - {self.issuer}"

    def save(self, *args, **kwargs):
        embedded_image = uploaded_image_to_data_uri(self.image)
        if embedded_image:
            self.image_data = embedded_image
            self.image = None
        super().save(*args, **kwargs)

    @property
    def image_src(self):
        if self.image_data:
            return self.image_data
        if self.image:
            return self.image.url
        return ""


class AboutSection(TimeStampedModel):
    title = models.CharField(max_length=120, default="About Me")
    full_name = models.CharField(max_length=120)
    hero_greeting = models.CharField(max_length=120, default="Hello, I'm")
    hero_headline = models.CharField(max_length=160, help_text="Main role or headline shown in the hero section.")
    intro_text = models.CharField(max_length=255, help_text="Short line shown beneath the typing animation.")
    bio = models.TextField(help_text="Longer biography for the about section.")
    profile_image = models.ImageField(upload_to="about/", blank=True, null=True)
    profile_image_data = models.TextField(blank=True, editable=False)
    typing_roles = models.CharField(
        max_length=255,
        blank=True,
        help_text="Comma-separated roles for the typing animation, for example: Django Developer, UI Enthusiast",
    )
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    resume_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-is_active", "-updated_at"]
        verbose_name = "about section"
        verbose_name_plural = "about sections"

    def __str__(self):
        return self.full_name

    def save(self, *args, **kwargs):
        embedded_image = uploaded_image_to_data_uri(self.profile_image)
        if embedded_image:
            self.profile_image_data = embedded_image
            self.profile_image = None
        super().save(*args, **kwargs)
        if self.is_active:
            AboutSection.objects.exclude(pk=self.pk).update(is_active=False)

    @property
    def typing_roles_list(self):
        if not self.typing_roles:
            return []
        return [role.strip() for role in self.typing_roles.split(",") if role.strip()]

    @property
    def profile_image_src(self):
        if self.profile_image_data:
            return self.profile_image_data
        if self.profile_image:
            return self.profile_image.url
        return ""


class ContactMessage(TimeStampedModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"
