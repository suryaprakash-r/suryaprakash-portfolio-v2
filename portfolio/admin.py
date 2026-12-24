from django.contrib import admin
from .models import Project, CreativeWork, CreativeImage, ContactEnquiry



@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
        "is_featured",
        "is_published",
        "created_at",
    )

    list_filter = (
        "category",
        "is_featured",
        "is_published",
    )

    search_fields = (
        "title",
        "short_description",
        "technologies",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    list_editable = (
        "is_featured",
        "is_published",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        ("Project Information", {
            "fields": (
                "title",
                "slug",
                "category",
                "short_description",
                "technologies",
                "thumbnail",
            )
        }),

        ("Project Links", {
            "fields": (
                "github_url",
                "live_url",
            )
        }),

        ("Homepage Visibility", {
            "fields": (
                "is_featured",
                "is_published",
            )
        }),

        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )


class CreativeImageInline(admin.TabularInline):
    model = CreativeImage
    extra = 1
    fields = ("image", "caption", "display_order")



@admin.register(CreativeWork)
class CreativeWorkAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
        "is_featured",
        "is_published",
        "created_at",
    )

    list_filter = (
        "category",
        "is_featured",
        "is_published",
    )

    search_fields = (
        "title",
        "description",
        "project_story",
        "shoot_location",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    list_editable = (
        "is_featured",
        "is_published",
    )

    inlines = [CreativeImageInline]

    readonly_fields = ("created_at",)

    fieldsets = (
        ("Creative Work Details", {
            "fields": (
                "title",
                "slug",
                "category",
                "description",
                "cover_image",
                "cover_position",
            )
        }),

        ("Project Story & Production Details", {
            "fields": (
                "project_story",
                "shoot_location",
                "editing_details",
            )
        }),

        ("Instagram Credits", {
            "fields": (
                "model_instagram",
                "photographer_instagram",
            )
        }),

        ("Visibility", {
            "fields": (
                "is_featured",
                "is_published",
            )
        }),

        ("Timestamps", {
            "fields": ("created_at",)
        }),
    )

    
@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "service",
        "budget",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "service",
        "budget",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "company_name",
        "project_details",
    )

    list_editable = ("status",)

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)