from django.urls import path
from . import views

app_name = 'finodax_home'

urlpatterns = [
    path('', views.home, name='home'),
    path('service/<slug:slug>/<uuid:uuid>', views.service, name='service'),
    path('project/<slug:slug>/<uuid:uuid>', views.project, name='project'),
    path('blogs/', views.blogs, name='blogs'),
    path('blog/<slug:slug>/<uuid:uuid>', views.blog, name='blog'),
    path('contact/submit/', views.contact_form_submit, name='contact_submit'),
    path('privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path('terms-of-service/', views.terms_of_service, name='terms_of_service'),
    path('cookie-policy/', views.cookie_policy, name='cookie_policy'),
]
