// ========================================
// FINODAX - JavaScript
// ========================================

document.addEventListener('DOMContentLoaded', function() {
  // Mobile Menu Toggle
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const mobileNav = document.getElementById('mobileNav');
  const menuIcon = document.getElementById('menuIcon');
  const closeIcon = document.getElementById('closeIcon');

  if (mobileMenuBtn && mobileNav) {
    mobileMenuBtn.addEventListener('click', function() {
      const isOpen = !mobileNav.classList.contains('hidden');
      
      if (isOpen) {
        mobileNav.classList.add('hidden');
        menuIcon.classList.remove('hidden');
        closeIcon.classList.add('hidden');
      } else {
        mobileNav.classList.remove('hidden');
        menuIcon.classList.add('hidden');
        closeIcon.classList.remove('hidden');
      }
    });

    // Close mobile menu when clicking a link
    const mobileNavLinks = mobileNav.querySelectorAll('a');
    mobileNavLinks.forEach(function(link) {
      link.addEventListener('click', function() {
        mobileNav.classList.add('hidden');
        menuIcon.classList.remove('hidden');
        closeIcon.classList.add('hidden');
      });
    });
  }

  // Contact Form Submission
  const contactForm = document.getElementById('contactForm');
  const toast = document.getElementById('toast');

  if (contactForm) {
    // Set form timestamp when page loads
    const timestampField = document.getElementById('form_timestamp');
    if (timestampField) {
      timestampField.value = Date.now();
    }
    
    // Track submission attempts for rate limiting
    let lastSubmissionTime = 0;
    const MIN_SUBMISSION_INTERVAL = 5000; // 5 seconds between submissions
    
    contactForm.addEventListener('submit', function(e) {
      e.preventDefault();
      
      // Check rate limiting
      const currentTime = Date.now();
      if (currentTime - lastSubmissionTime < MIN_SUBMISSION_INTERVAL) {
        alert('Please wait a moment before submitting again.');
        return;
      }
      
      // Check honeypot field
      const honeypotField = document.getElementById('website');
      if (honeypotField && honeypotField.value.trim() !== '') {
        // Bot detected - silently fail
        console.log('Bot detected via honeypot');
        return;
      }
      
      // Check minimum time spent on form (prevent too-fast submissions)
      const formTimestamp = timestampField ? parseInt(timestampField.value) : 0;
      const timeSpent = currentTime - formTimestamp;
      if (timeSpent < 3000) { // Less than 3 seconds
        alert('Please take a moment to review your message before submitting.');
        return;
      }
      
      // Get form data
      const formData = {
        name: document.getElementById('name').value.trim(),
        email: document.getElementById('email').value.trim(),
        company: document.getElementById('company').value.trim(),
        message: document.getElementById('message').value.trim(),
        website: honeypotField ? honeypotField.value : '', // Include honeypot
        form_timestamp: formTimestamp
      };
      
      // Get CSRF token from form
      const csrfToken = contactForm.querySelector('[name=csrfmiddlewaretoken]');
      const csrfTokenValue = csrfToken ? csrfToken.value : getCookie('csrftoken');
      
      // Get submit button
      const submitButton = contactForm.querySelector('button[type="submit"]');
      const originalButtonText = submitButton.innerHTML;
      
      // Disable button and show loading state
      submitButton.disabled = true;
      submitButton.innerHTML = 'Sending...';
      
      // Send AJAX request
      fetch('/contact/submit/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfTokenValue
        },
        body: JSON.stringify(formData)
      })
      .then(response => response.json())
      .then(data => {
        if (data.success) {
          // Show success toast
          if (toast) {
            const toastContent = toast.querySelector('.toast-content');
            if (toastContent) {
              toastContent.innerHTML = `
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/>
                </svg>
                <div>
                  <strong>Message Sent!</strong>
                  <p>${data.message}</p>
                </div>
              `;
            }
            toast.classList.remove('hidden');
            
            // Hide toast after 5 seconds
            setTimeout(function() {
              toast.classList.add('hidden');
            }, 5000);
          }
          
          // Reset form and update timestamp
          contactForm.reset();
          if (timestampField) {
            timestampField.value = Date.now();
          }
          lastSubmissionTime = currentTime;
        } else {
          // Show error message
          alert(data.message || 'An error occurred. Please try again.');
        }
      })
      .catch(error => {
        console.error('Error:', error);
        alert('An error occurred. Please try again later.');
      })
      .finally(() => {
        // Re-enable button
        submitButton.disabled = false;
        submitButton.innerHTML = originalButtonText;
      });
    });
  }
  
  // Helper function to get CSRF token from cookies (fallback)
  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }

  // Smooth scroll for anchor links (fallback for browsers without CSS scroll-behavior)
  const anchorLinks = document.querySelectorAll('a[href^="#"]');
  anchorLinks.forEach(function(link) {
    link.addEventListener('click', function(e) {
      const href = this.getAttribute('href');
      if (href === '#') return;
      
      const target = document.querySelector(href);
      if (target) {
        e.preventDefault();
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });

  // Add scroll-based navbar background
  const navbar = document.querySelector('.navbar');
  if (navbar) {
    window.addEventListener('scroll', function() {
      if (window.scrollY > 50) {
        navbar.style.background = 'hsla(210, 40%, 98%, 0.95)';
      } else {
        navbar.style.background = 'hsla(210, 40%, 98%, 0.8)';
      }
    });
  }

  // Intersection Observer for fade-in animations on scroll
  const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
  };

  const observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('animate-fade-up');
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  // Observe elements with data-animate attribute
  const animateElements = document.querySelectorAll('[data-animate]');
  animateElements.forEach(function(el) {
    el.style.opacity = '0';
    observer.observe(el);
  });

  // Update copyright year
  const copyrightYear = document.querySelector('.copyright');
  if (copyrightYear) {
    const year = new Date().getFullYear();
    copyrightYear.textContent = copyrightYear.textContent.replace('2024', year);
  }
});

// ========================================
// Image Aspect Ratio Adjustment
// ========================================

function adjustImageFit(img) {
  // Wait for image to load completely
  if (img.complete && img.naturalHeight !== 0) {
    const aspectRatio = img.naturalWidth / img.naturalHeight;
    
    // If image is very wide (aspect ratio > 2.5), use cover with top positioning
    if (aspectRatio > 2.5) {
      img.style.objectFit = 'cover';
      img.style.objectPosition = 'center top';
    }
    // If image is wide (aspect ratio > 1.8), use cover with center positioning  
    else if (aspectRatio > 1.8) {
      img.style.objectFit = 'cover';
      img.style.objectPosition = 'center center';
    }
    // If image is very tall (aspect ratio < 0.7), use cover with center positioning  
    else if (aspectRatio < 0.7) {
      img.style.objectFit = 'cover';
      img.style.objectPosition = 'center center';
    }
    // For normal aspect ratios, use contain to show full image
    else {
      img.style.objectFit = 'contain';
      img.style.objectPosition = 'center center';
    }
  } else {
    // If image hasn't loaded yet, try again after a short delay
    setTimeout(() => adjustImageFit(img), 100);
  }
}

// Apply to existing images on page load
document.addEventListener('DOMContentLoaded', function() {
  const portfolioImages = document.querySelectorAll('.portfolio-img');
  portfolioImages.forEach(img => {
    if (img.complete) {
      adjustImageFit(img);
    }
  });
});