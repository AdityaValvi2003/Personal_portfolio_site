from django.contrib import admin
from django.utils.html import format_html

from .models import AboutSection, Certificate, ContactMessage, Project, Skill, Technology

admin.site.site_header = "Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage portfolio content"


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "updated_at")
    search_fields = ("name",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "display_order", "updated_at")
    list_filter = ("category",)
    list_editable = ("display_order", "proficiency")
    search_fields = ("name", "description")
    ordering = ("display_order", "name")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "is_featured", "display_order", "completed_on", "updated_at")
    list_filter = ("is_featured", "technologies")
    list_editable = ("is_featured", "display_order")
    search_fields = ("title", "summary", "description")
    filter_horizontal = ("technologies",)
    readonly_fields = ("featured_image_preview", "created_at", "updated_at")
    fieldsets = (
        (
            "Project Details",
            {
                "fields": (
                    "title",
                    "summary",
                    "description",
                    "featured_image",
                    "featured_image_preview",
                    "technologies",
                    "display_order",
                    "is_featured",
                )
            },
        ),
        ("Links", {"fields": ("live_url", "source_url", "case_study_url")}),
        ("Publishing", {"fields": ("completed_on", "created_at", "updated_at")}),
    )

    @admin.display(description="Current image")
    def featured_image_preview(self, obj):
        if not obj.featured_image_src:
            return "No image uploaded"
        return format_html(
            '<img src="{}" alt="{}" style="max-width: 220px; border-radius: 12px;" />',
            obj.featured_image_src,
            obj.title,
        )


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "issue_date", "display_order", "updated_at")
    list_filter = ("issuer",)
    list_editable = ("display_order",)
    search_fields = ("title", "issuer", "credential_id")
    readonly_fields = ("image_preview", "created_at", "updated_at")

    fieldsets = (
        (
            "Certificate Details",
            {"fields": ("title", "issuer", "description", "issue_date", "credential_id", "credential_url", "image", "image_preview", "display_order")},
        ),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )

    @admin.display(description="Current image")
    def image_preview(self, obj):
        if not obj.image_src:
            return "No image uploaded"
        return format_html(
            '<img src="{}" alt="{}" style="max-width: 220px; border-radius: 12px;" />',
            obj.image_src,
            obj.title,
        )


@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ("full_name", "hero_headline", "email", "is_active", "updated_at")
    list_editable = ("is_active",)
    search_fields = ("full_name", "hero_headline", "intro_text", "bio")
    readonly_fields = ("profile_image_preview", "created_at", "updated_at")
    fieldsets = (
        (
            "Hero Content",
            {"fields": ("title", "full_name", "hero_greeting", "hero_headline", "typing_roles", "intro_text")},
        ),
        ("About Details", {"fields": ("bio", "profile_image", "profile_image_preview", "location", "email", "phone", "resume_url")}),
        ("Social Links", {"fields": ("github_url", "linkedin_url", "twitter_url")}),
        ("Status", {"fields": ("is_active", "created_at", "updated_at")}),
    )

    @admin.display(description="Current image")
    def profile_image_preview(self, obj):
        if not obj.profile_image_src:
            return "No image uploaded"
        return format_html(
            '<img src="{}" alt="{}" style="max-width: 220px; border-radius: 12px;" />',
            obj.profile_image_src,
            obj.full_name,
        )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at", "updated_at")

    actions = ("mark_as_read", "mark_as_unread")

    @admin.action(description="Mark selected messages as read")
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)

    @admin.action(description="Mark selected messages as unread")
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
