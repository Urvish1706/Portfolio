from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Hero,
    About,
    Education,
    Experience,
    Skill,
    Resume,
    SocialLink,
    Project,
    Certificate,
    ContactMessage
)

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "profession",
        "profile_preview",
    )

    def profile_preview(self, obj):
        if obj.profile_image:
            return format_html(
                '<img src="{}" width="60" style="border-radius:50%;">',
                obj.profile_image.url
            )
        return "-"

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "experience_years",
        "completed_projects",
        "happy_clients",
    )

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):

    list_display = (
        "degree",
        "institute",
        "year",
    )

    search_fields = (
        "degree",
        "institute",
    )

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):

    list_display = (
        "company",
        "designation",
        "duration",
        "current",
    )

    list_filter = (
        "current",
    )

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "percentage",
    )

    list_filter = (
        "category",
    )

    search_fields = (
        "name",
    )

from django.contrib import admin
from .models import Resume

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('file', 'updated_at')

@admin.register(SocialLink)
class SocialAdmin(admin.ModelAdmin):

    list_display = (
        "platform",
        "url",
    )

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "featured",
        "created",
        "preview",
    )

    list_filter = (
        "featured",
    )

    search_fields = (
        "title",
        "technologies",
    )

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80">',
                obj.image.url
            )
        return "-"
    
@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "organization",
        "preview",
    )

    search_fields = (
        "title",
        "organization",
    )

    def preview(self, obj):
        if obj.certificate:
            return format_html(
                '<img src="{}" width="80">',
                obj.certificate.url
            )
        return "-"

@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "subject",
        "created",
    )

    search_fields = (
        "name",
        "email",
    )

    readonly_fields = (
        "created",
    )

    ordering = (
        "-created",
    )
    