from .models import HomePage, Services, ContactUs, Config


def home_page_context(request):
    """
    Context processor to make common data available in all templates.
    """
    try:
        home_page = HomePage.objects.all().first()
    except HomePage.DoesNotExist:
        home_page = None
    
    try:
        services = Services.objects.all()[:6]
    except Services.DoesNotExist:
        services = None
    
    try:
        contact_us = ContactUs.objects.all().first()
    except ContactUs.DoesNotExist:
        contact_us = None

    try:
        config = Config.objects.all().first()
    except Config.DoesNotExist:
        config = None
    
    return {
        'home_page': home_page,
        'footer_services': services,  # Use different name to avoid conflict
        'contact_us': contact_us,
        'config': config,
    }

