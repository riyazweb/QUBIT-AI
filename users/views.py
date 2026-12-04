"""Views for the users app.
Includes dashboard, profile, settings, AI chat, quantum circuit tools, learning center, saved projects, reports, and logout.
Authentication is handled by django-allauth; we provide thin wrappers for additional pages.
"""

from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView, FormView, RedirectView
from .forms import ProfileForm
from .models import Profile

# Dashboard – shows summary of user activity
class DashboardView(TemplateView):
    template_name = 'users/dashboard.html'

# Profile – edit user profile
class ProfileView(FormView):
    template_name = 'users/profile.html'
    form_class = ProfileForm
    success_url = reverse_lazy('users:profile')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        if self.request.user.is_authenticated:
            profile, _ = Profile.objects.get_or_create(user=self.request.user)
            kwargs['instance'] = profile
        return kwargs

    def form_valid(self, form):
        profile = form.save(commit=False)
        if self.request.user.is_authenticated:
            profile.user = self.request.user
        profile.save()
        return super().form_valid(form)

# Settings – save & view user UI/backend preferences
class SettingsView(TemplateView):
    template_name = 'users/settings.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            profile, _ = Profile.objects.get_or_create(user=self.request.user)
            context['profile'] = profile
        return context

    def post(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            profile, _ = Profile.objects.get_or_create(user=request.user)
            backend = request.POST.get('backend', profile.preferred_backend)
            theme = request.POST.get('theme', profile.theme)
            profile.preferred_backend = backend
            profile.theme = theme
            profile.save()
            from django.contrib import messages
            messages.success(request, "Preferences saved successfully to SQLite database!")
        return self.get(request, *args, **kwargs)

# AI Chat – simple page that will later be connected to DRF/API
class AIChatView(TemplateView):
    template_name = 'users/ai_chat.html'

# Quantum Circuit creation page
class CircuitCreateView(TemplateView):
    template_name = 'users/circuit_create.html'

# Quantum Circuit upload page
class CircuitUploadView(TemplateView):
    template_name = 'users/circuit_upload.html'

# Circuit optimizer page
class CircuitOptimizerView(TemplateView):
    template_name = 'users/circuit_optimizer.html'

# Quantum simulator page
class SimulatorView(TemplateView):
    template_name = 'users/simulator.html'

# Learning center page
class LearningCenterView(TemplateView):
    template_name = 'users/learning.html'

# Algorithm library page
class AlgorithmLibraryView(TemplateView):
    template_name = 'users/algorithm_library.html'

# Chat history page
class ChatHistoryView(TemplateView):
    template_name = 'users/chat_history.html'

# Saved projects page
class SavedProjectsView(TemplateView):
    template_name = 'users/saved_projects.html'

# Reports page
class ReportsView(TemplateView):
    template_name = 'users/reports.html'

# Logout – uses Django's auth logout then redirects to home
class LogoutView(RedirectView):
    url = reverse_lazy('home:landing')

    def get(self, request, *args, **kwargs):
        auth_logout(request)
        return super().get(request, *args, **kwargs)
