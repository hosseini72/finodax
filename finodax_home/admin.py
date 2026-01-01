from django.contrib import admin
from django.db import models
from tinymce.widgets import AdminTinyMCE
from .models import (
    HomePage, AboutUs, Services, ContactUs,
    Portfolio, PortfolioCategory, ContactUsForm, Blog, BlogCategory,
    ProjectKeyFeatures, Config,
)


class HomePageAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'subtitle')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'subtitle')
        }),
        ('Content', {
            'fields': ('subtitle_description',)
        }),
        ('Images', {
            'fields': ('image', 'logo', 'background_image')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }

class ProjectKeyFeaturesAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at', 'project')
    search_fields = ('title', 'project__title')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'project')
        }),
        ('Content', {
            'fields': ('description',)
        }),
        ('Media', {
            'fields': ('icon',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }

class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'projects_completed', 'satisfied_clients', 'created_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'subtitle')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'subtitle')
        }),
        ('Content', {
            'fields': ('description', 'subtitle_description')
        }),
        ('Statistics', {
            'fields': ('projects_completed', 'satisfied_clients', 'years_of_experience', 
                      'team_members', 'awards_won')
        }),
        ('Images', {
            'fields': ('image',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class ServicesAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'subtitle')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'subtitle')
        }),
        ('Content', {
            'fields': ('short_description', 'description')
        }),
        ('Images', {
            'fields': ('image', 'icon')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'uuid'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at', 'uuid')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class ContactUsAdmin(admin.ModelAdmin):
    list_display = ('title', 'email', 'phone', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'description', 'email', 'phone', 'address')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address')
        }),
        ('Social Media Links', {
            'fields': ('facebook', 'X', 'instagram', 'linkedin', 'youtube', 'whatsapp'),
            'description': 'Enter full URLs for social media profiles (e.g., https://facebook.com/yourpage)'
        }),
        ('Media', {
            'fields': ('logo', 'image'),
            'description': 'Logo will be displayed in footer. Image can be used for contact page if needed.'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class PortfolioCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'description')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name',)
        }),
        ('Content', {
            'fields': ('description',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'link', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at', 'category')
    search_fields = ('title', 'excerpt', 'short_description')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'order')
        }),
        ('Content', {
            'fields': ('excerpt', 'short_description', 'description')
        }),
        ('Media', {
            'fields': ('image', 'link')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class ContactUsFormAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'company', 'created_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'email', 'company', 'message')
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'company')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug')
        }),
        ('Content', {
            'fields': ('description',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'status', 'is_featured', 'published_date', 'views_count', 'created_at')
    list_filter = ('status', 'is_featured', 'created_at', 'updated_at', 'published_date', 'category')
    search_fields = ('title', 'author', 'category__name', 'tags', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at', 'uuid', 'views_count')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'author', 'category', 'tags')
        }),
        ('Content', {
            'fields': ('excerpt', 'description')
        }),
        ('Media', {
            'fields': ('image', 'link')
        }),
        ('Publishing', {
            'fields': ('status', 'is_featured', 'published_date')
        }),
        ('Statistics', {
            'fields': ('views_count',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'uuid'),
            'classes': ('collapse',)
        }),
    )
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


class ConfigAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'footer_description')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'footer_description')
        }),
        ('Footer Branding', {
            'fields': ('footer_logo',)
        }),
        ('Legal Policies', {
            'fields': ('privacy_policy', 'terms_of_service', 'cookie_policy'),
            'description': 'Legal policy content displayed on the website'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    formfield_overrides = {
        models.TextField: {'widget': AdminTinyMCE()},
    }


# Register all models
admin.site.register(HomePage, HomePageAdmin)
admin.site.register(AboutUs, AboutUsAdmin)
admin.site.register(Services, ServicesAdmin)
admin.site.register(ContactUs, ContactUsAdmin)
admin.site.register(PortfolioCategory, PortfolioCategoryAdmin)
admin.site.register(Portfolio, PortfolioAdmin)
admin.site.register(ContactUsForm, ContactUsFormAdmin)
admin.site.register(BlogCategory, BlogCategoryAdmin)
admin.site.register(Blog, BlogAdmin)
admin.site.register(ProjectKeyFeatures, ProjectKeyFeaturesAdmin)
admin.site.register(Config, ConfigAdmin)