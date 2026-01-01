from django import forms
from .models import ContactUsForm
import time


class ContactForm(forms.ModelForm):
    """Contact form for project inquiries with bot protection"""
    
    # Honeypot field - should be empty
    website = forms.CharField(required=False, widget=forms.HiddenInput())
    
    # Timestamp field for timing validation
    form_timestamp = forms.CharField(required=False, widget=forms.HiddenInput())
    
    class Meta:
        model = ContactUsForm
        fields = ['name', 'email', 'company', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'John Doe',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'john@company.com',
                'required': True
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Company'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tell us about your project...',
                'rows': 5,
                'required': True
            }),
        }
        labels = {
            'name': 'Your Name',
            'email': 'Email Address',
            'company': 'Company Name',
            'message': 'Project Details',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].required = True
        self.fields['email'].required = True
        self.fields['message'].required = True
        self.fields['company'].required = False
    
    def clean_website(self):
        """Honeypot field validation - should be empty"""
        website = self.cleaned_data.get('website', '')
        if website.strip():
            raise forms.ValidationError("Bot detected")
        return website
    
    def clean_form_timestamp(self):
        """Validate form submission timing"""
        timestamp_str = self.cleaned_data.get('form_timestamp', '')
        if not timestamp_str:
            raise forms.ValidationError("Invalid form submission")
        
        try:
            form_timestamp = int(timestamp_str)
            current_time = int(time.time() * 1000)  # Convert to milliseconds
            time_spent = current_time - form_timestamp
            
            # Check if form was submitted too quickly (less than 3 seconds)
            if time_spent < 3000:
                raise forms.ValidationError("Form submitted too quickly")
            
            # Check if form is too old (more than 1 hour)
            if time_spent > 3600000:
                raise forms.ValidationError("Form session expired")
                
        except (ValueError, TypeError):
            raise forms.ValidationError("Invalid timestamp")
        
        return timestamp_str
    
    def clean_company(self):
        """Convert empty company string to None"""
        company = self.cleaned_data.get('company')
        if company and company.strip():
            return company.strip()
        return None
    
    def clean_message(self):
        """Additional message validation"""
        message = self.cleaned_data.get('message', '')
        
        # Check for suspicious patterns
        suspicious_patterns = [
            'http://', 'https://', 'www.', '.com', '.net', '.org',
            'click here', 'visit now', 'buy now', 'free money'
        ]
        
        message_lower = message.lower()
        for pattern in suspicious_patterns:
            if pattern in message_lower:
                raise forms.ValidationError("Message contains suspicious content")
        
        # Check message length
        if len(message) < 10:
            raise forms.ValidationError("Message is too short")
        
        if len(message) > 2000:
            raise forms.ValidationError("Message is too long")
        
        return message
