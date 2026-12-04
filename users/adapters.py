from allauth.account.adapter import DefaultAccountAdapter
from django.urls import reverse
from django.contrib.auth import logout
from django.contrib import messages

class CustomAccountAdapter(DefaultAccountAdapter):
    def get_login_redirect_url(self, request):
        user = request.user
        if user.is_authenticated and (user.is_staff or user.is_superuser):
            return reverse('admin_panel:dashboard')
        return reverse('users:dashboard')

    def get_signup_redirect_url(self, request):
        messages.success(request, "Account created successfully! Welcome to your QuantumAI Workspace.")
        return reverse('users:dashboard')
