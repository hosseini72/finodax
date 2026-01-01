from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.conf import settings
from django.views.decorators.http import require_http_methods
import os
from datetime import datetime


def check_staff(request):
    """Check if user is staff, return JSON error if not"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    if not request.user.is_staff:
        return JsonResponse({'error': 'Staff access required'}, status=403)
    return None


@csrf_exempt
@require_http_methods(["POST"])
def upload_image(request):
    """
    Handle image uploads for TinyMCE editor in admin panel
    """
    # Check authentication
    auth_error = check_staff(request)
    if auth_error:
        return auth_error
    
    if 'file' not in request.FILES:
        return JsonResponse({'error': 'No file provided'}, status=400)

    file = request.FILES['file']

    # Validate file type (images only)
    allowed_types = [
        'image/jpeg', 'image/jpg', 'image/png',
        'image/gif', 'image/webp', 'image/svg+xml'
    ]

    if file.content_type not in allowed_types:
        return JsonResponse({
            'error': 'Invalid file type. Only images are allowed.'
        }, status=400)

    # Validate file size (max 10MB)
    max_size = 10 * 1024 * 1024
    if file.size > max_size:
        return JsonResponse({
            'error': 'File size exceeds 10MB limit'
        }, status=400)

    # Create upload directory
    upload_dir = 'tinymce_uploads/images'
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{timestamp}_{file.name}"
    file_path = os.path.join(upload_dir, filename)

    # Save file
    try:
        saved_path = default_storage.save(file_path, ContentFile(file.read()))
        file_url = default_storage.url(saved_path)

        # Return JSON response in TinyMCE format
        return JsonResponse({
            'location': file_url
        })
    except Exception as e:
        return JsonResponse({
            'error': f'Upload failed: {str(e)}'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def upload_media(request):
    """
    Handle media/video uploads for TinyMCE editor in admin panel
    """
    # Check authentication
    auth_error = check_staff(request)
    if auth_error:
        return auth_error
    
    if 'file' not in request.FILES:
        return JsonResponse({'error': 'No file provided'}, status=400)

    file = request.FILES['file']

    # Validate file type (videos)
    allowed_types = [
        'video/mp4', 'video/webm', 'video/ogg',
        'video/quicktime', 'video/x-msvideo',
        'video/x-matroska', 'video/avi', 'video/mpeg'
    ]
    
    # Also check file extension as fallback
    allowed_extensions = ['.mp4', '.webm', '.ogg', '.ogv', '.mov', '.avi', '.mkv', '.mpeg', '.mpg']
    file_ext = os.path.splitext(file.name)[1].lower()

    if file.content_type not in allowed_types and file_ext not in allowed_extensions:
        return JsonResponse({
            'error': 'Invalid file type. Only videos are allowed. Supported formats: MP4, WebM, OGG, MOV, AVI, MKV'
        }, status=400)

    # Validate file size (max 50MB for videos)
    max_size = 50 * 1024 * 1024
    if file.size > max_size:
        return JsonResponse({
            'error': 'File size exceeds 50MB limit'
        }, status=400)

    # Create upload directory
    upload_dir = 'tinymce_uploads/videos'
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{timestamp}_{file.name}"
    file_path = os.path.join(upload_dir, filename)

    # Save file
    try:
        saved_path = default_storage.save(file_path, ContentFile(file.read()))
        file_url = default_storage.url(saved_path)

        # Return JSON response in TinyMCE format
        return JsonResponse({
            'location': file_url
        })
    except Exception as e:
        return JsonResponse({
            'error': f'Upload failed: {str(e)}'
        }, status=500)

