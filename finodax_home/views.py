from django.shortcuts import redirect, render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_protect
from django.core.cache import cache
import json
import logging
from .models import (
    Services, Portfolio, Blog, BlogCategory, HomePage, AboutUs,
    ProjectKeyFeatures, ContactUs, Config
)
from .forms import ContactForm

logger = logging.getLogger(__name__)


def get_client_ip(request):
    """Get the client's IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


# Create your views here.
# @cache_page(60 * 15)  # Cache for 15 minutes
def home(request):
    try:
        service = Services.objects.all()[:6]
    except Services.DoesNotExist:
        service = None
    
    try:
        project = Portfolio.objects.all()[:9]
    except Portfolio.DoesNotExist:
        project = None
    
    try:
        blog = Blog.objects.all()[:3]
    except Blog.DoesNotExist:
        blog = None
    
    try:
        home_page = HomePage.objects.all().first()
    except HomePage.DoesNotExist:
        home_page = None

    try:
        about_us = AboutUs.objects.all().first()
    except AboutUs.DoesNotExist:
        about_us = None

    try:
        contact_us = ContactUs.objects.all().first()
    except ContactUs.DoesNotExist:
        contact_us = None

    context = {
        'service': service, 
        'project': project,
        'blog': blog,
        'home_page': home_page,
        'about_us': about_us,
        'contact_us': contact_us,
    }
    return render(request, 'index.html', context)


def service(request, slug, uuid):
    
    try:
        service = Services.objects.get(slug=slug, uuid=uuid)
    except Services.DoesNotExist:
        return redirect('finodax_home:home')

    context = {
        'service': service,
    }
    return render(request, 'service.html', context)


def project(request, slug, uuid):
    try:
        project = Portfolio.objects.get(slug=slug, uuid=uuid)
    except Portfolio.DoesNotExist:
        return redirect('finodax_home:home')

    key_features = ProjectKeyFeatures.objects.filter(project=project).order_by('created_at')
    related_projects = (
        Portfolio.objects.exclude(pk=project.pk)
        .select_related('category')
        .order_by('order', '-created_at')[:3]
    )

    context = {
        'project': project,
        'key_features': key_features,
        'related_projects': related_projects,
    }
    return render(request, 'project.html', context)


def blogs(request):
    """Blog list view with filtering and pagination"""
    blog_list = Blog.objects.filter(status='published').order_by('-published_date', '-created_at')
    
    # Get all categories for filter
    categories = BlogCategory.objects.all().order_by('name')
    
    # Filter by category if provided
    category_slug = request.GET.get('category')
    if category_slug:
        blog_list = blog_list.filter(category__slug=category_slug)
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        blog_list = blog_list.filter(
            Q(title__icontains=search_query) |
            Q(excerpt__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(tags__icontains=search_query) |
            Q(author__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(blog_list, 9)  # Show 9 blogs per page
    page = request.GET.get('page')
    try:
        blogs = paginator.page(page)
    except PageNotAnInteger:
        blogs = paginator.page(1)
    except EmptyPage:
        blogs = paginator.page(paginator.num_pages)
    
    # Get featured blogs
    featured_blogs = Blog.objects.filter(status='published', is_featured=True).order_by('-published_date')[:3]
    
    # Get recent blogs (excluding featured)
    recent_blogs = Blog.objects.filter(status='published', is_featured=False).order_by('-published_date')[:5]
    
    context = {
        'blogs': blogs,
        'categories': categories,
        'featured_blogs': featured_blogs,
        'recent_blogs': recent_blogs,
        'current_category': category_slug,
        'search_query': search_query,
    }
    return render(request, 'blog_list.html', context)


def blog(request, slug, uuid):
    """Blog detail view"""
    blog_post = get_object_or_404(Blog, slug=slug, uuid=uuid, status='published')
    
    # Increment view count
    blog_post.increment_views()
    
    # Get related blogs (same category, excluding current)
    related_blogs = Blog.objects.filter(
        category=blog_post.category,
        status='published'
    ).exclude(uuid=blog_post.uuid).order_by('-published_date')[:3]
    
    # If not enough related blogs, get recent ones
    if related_blogs.count() < 3:
        additional_blogs = Blog.objects.filter(
            status='published'
        ).exclude(uuid=blog_post.uuid).exclude(
            uuid__in=[b.uuid for b in related_blogs]
        ).order_by('-published_date')[:3 - related_blogs.count()]
        related_blogs = list(related_blogs) + list(additional_blogs)
    
    # Get all categories
    categories = BlogCategory.objects.all().order_by('name')
    
    context = {
        'blog': blog_post,
        'related_blogs': related_blogs,
        'categories': categories,
    }
    return render(request, 'blog_details.html', context)


@csrf_protect
@require_http_methods(["POST"])
def contact_form_submit(request):
    """Handle contact form submission via AJAX with bot protection"""
    try:
        # Rate limiting check
        client_ip = get_client_ip(request)
        cache_key = f"contact_form_rate_limit_{client_ip}"
        
        # Check if IP has submitted recently (within 30 seconds)
        if cache.get(cache_key):
            logger.warning(f"Rate limit exceeded for IP: {client_ip}")
            return JsonResponse({
                'success': False,
                'message': 'Please wait before submitting another message.'
            }, status=429)
        
        # Parse JSON data
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
            return JsonResponse({
                'success': False,
                'message': 'Invalid request data.'
            }, status=400)
        
        # Create form instance
        form = ContactForm(data)
        
        # Log form data for debugging
        logger.info(f"Form data received: {data}")
        logger.info(f"Form is_valid: {form.is_valid()}")
        
        if form.is_valid():
            try:
                # Save the form with additional security info
                contact_instance = form.save(commit=False)
                contact_instance.ip_address = client_ip
                contact_instance.user_agent = request.META.get('HTTP_USER_AGENT', '')[:500]  # Limit length
                contact_instance.save()
                
                # Set rate limiting cache (30 seconds)
                cache.set(cache_key, True, 30)
                
                logger.info(
                    f"Contact form saved successfully: "
                    f"ID={contact_instance.id}, "
                    f"Name={contact_instance.name}, "
                    f"IP={client_ip}"
                )
                return JsonResponse({
                    'success': True,
                    'message': (
                        'Thank you for your message! '
                        'We\'ll get back to you within 24 hours.'
                    )
                }, status=200)
            except Exception as save_error:
                logger.error(f"Error saving contact form: {save_error}")
                return JsonResponse({
                    'success': False,
                    'message': f'Error saving form: {str(save_error)}'
                }, status=500)
        else:
            logger.warning(f"Form validation errors: {form.errors}")
            return JsonResponse({
                'success': False,
                'message': 'Please correct the errors in the form.',
                'errors': form.errors
            }, status=400)
    except Exception as e:
        logger.error(f"Unexpected error in contact_form_submit: {e}", exc_info=True)
        return JsonResponse({
            'success': False,
            'message': 'An error occurred. Please try again later.'
        }, status=500)


def privacy_policy(request):
    """Privacy Policy page view"""
    try:
        config = Config.objects.all().first()
    except Config.DoesNotExist:
        config = None
    
    context = {
        'config': config,
        'page_title': 'Privacy Policy',
    }
    return render(request, 'privacy_policy.html', context)


def terms_of_service(request):
    """Terms of Service page view"""
    try:
        config = Config.objects.all().first()
    except Config.DoesNotExist:
        config = None
    
    context = {
        'config': config,
        'page_title': 'Terms of Service',
    }
    return render(request, 'terms_of_service.html', context)


def cookie_policy(request):
    """Cookie Policy page view"""
    try:
        config = Config.objects.all().first()
    except Config.DoesNotExist:
        config = None
    
    context = {
        'config': config,
        'page_title': 'Cookie Policy',
    }
    return render(request, 'cookie_policy.html', context)
