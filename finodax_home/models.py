
from uuid import uuid4
from django.db import models
from django.utils.text import slugify

# Create your models here.


class HomePage(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=100)
    subtitle_description = models.TextField()
    image = models.ImageField(upload_to='home_images/', null=True, blank=True)
    image_2 = models.ImageField(upload_to='home_images/', null=True, blank=True)
    image_3 = models.ImageField(upload_to='home_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    logo = models.ImageField(upload_to='home_images/', null=True, blank=True)
    background_image = models.ImageField(upload_to='home_images/', null=True, blank=True)

    class meta:
        verbose_name = 'Home page',
        verbose_name_plural = 'Home page'
        db_table = 'home_page'
    
    def __str__(self):
        return self.title


class AboutUs(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=100)
    description = models.TextField()
    subtitle_description = models.TextField()
    image = models.ImageField(upload_to='about_images/', null=True, blank=True)
    projects_completed = models.IntegerField()
    satisfied_clients = models.IntegerField()
    years_of_experience = models.IntegerField()
    team_members = models.IntegerField()
    awards_won = models.IntegerField()
    projects_completed = models.IntegerField()
    satisfied_clients = models.IntegerField()
    years_of_experience = models.IntegerField()
    team_members = models.IntegerField()
    awards_won = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        verbose_name = 'About us',
        verbose_name_plural = 'About us'
        db_table = 'about_us'

    def __str__(self):
        return self.title   

    class meta:
        verbose_name = 'About us',
        verbose_name_plural = 'About us'
        ordering = ['-created_at']


class Services(models.Model):
    uuid = models.UUIDField(default=uuid4, editable=False, unique=True)
    slug = models.SlugField(unique=True, blank=True, null=True)
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=100)
    short_description = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='services_images/', null=True, blank=True)
    icon = models.ImageField(upload_to='services_icons/', null=True, blank=True, help_text='Icon for the home page')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        verbose_name = 'Services',
        verbose_name_plural = 'Services'
        db_table = 'services'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class ContactUs(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='contact_images/', null=True, blank=True)
    logo = models.ImageField(upload_to='contact_images/', null=True, blank=True)
    email = models.EmailField(max_length=200, null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    facebook = models.URLField(max_length=200, null=True, blank=True)
    X = models.URLField(max_length=200, null=True, blank=True)
    instagram = models.URLField(max_length=200, null=True, blank=True)
    linkedin = models.URLField(max_length=200, null=True, blank=True)
    youtube = models.URLField(max_length=200, null=True, blank=True)
    whatsapp = models.URLField(max_length=200, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        verbose_name = 'Contact us',
        verbose_name_plural = 'Contact us'
        db_table = 'contact_us'

    def __str__(self):
        return self.title


class PortfolioCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        verbose_name = 'Portfolio category',
        verbose_name_plural = 'Portfolio category'
        db_table = 'portfolio_category'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Portfolio(models.Model):
    uuid = models.UUIDField(default=uuid4, editable=False, unique=True)
    category = models.ForeignKey('PortfolioCategory', on_delete=models.PROTECT, null=True)
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=True)
    excerpt = models.TextField()
    short_description = models.TextField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='portfolio_images/', null=True, blank=True)
    link = models.URLField(max_length=200)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        verbose_name = 'Portfolio',
        verbose_name_plural = 'Portfolio'
        db_table = 'portfolio'
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super().save(*args, **kwargs)

class ProjectKeyFeatures(models.Model):
    project = models.ForeignKey('Portfolio', on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='project_key_features_icons/', null=True, blank=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class meta:
        verbose_name = 'Project key features',
        verbose_name_plural = 'Project key features'
        db_table = 'project_key_features'

    def __str__(self):
        return self.title


class ContactUsForm(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Contact us form'
        verbose_name_plural = 'Contact us forms'
        db_table = 'contact_us_form'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.email}"

class BlogCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Blog category'
        verbose_name_plural = 'Blog categories'
        db_table = 'blog_category'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Blog(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]
    
    uuid = models.UUIDField(default=uuid4, editable=False, unique=True)
    category = models.ForeignKey('BlogCategory', on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, null=True)
    excerpt = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='blog_images/', null=True, blank=True)
    link = models.URLField(max_length=200, blank=True, null=True)
    author = models.CharField(max_length=100)
    published_date = models.DateTimeField()
    tags = models.CharField(max_length=200, help_text='Comma-separated tags')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    views_count = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Blog'
        verbose_name_plural = 'Blogs'
        db_table = 'blog'
        ordering = ['-published_date', '-created_at']
        indexes = [
            models.Index(fields=['-published_date']),
            models.Index(fields=['status']),
            models.Index(fields=['category']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            # Ensure slug is unique
            original_slug = self.slug
            counter = 1
            while self.__class__.objects.filter(
                slug=self.slug
            ).exclude(uuid=self.uuid).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)

    def get_tags_list(self):
        """Return tags as a list"""
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',') if tag.strip()]
        return []

    def increment_views(self):
        """Increment view count"""
        self.views_count += 1
        self.save(update_fields=['views_count'])


class Config(models.Model):
    title = models.CharField(max_length=100)
    footer_description = models.TextField()
    footer_logo = models.ImageField(upload_to='config_images/', null=True, blank=True)
    privacy_policy = models.TextField(null=True, blank=True)
    terms_of_service = models.TextField(null=True, blank=True)
    cookie_policy = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Config'
        verbose_name_plural = 'Configs'
        db_table = 'config'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
