from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth import get_user_model
from assistant.models import GeneratedCircuit
from simulator.models import QuantumSimulation
from learning.models import Course, Lesson
from reports.models import GeneratedReport
from .models import SystemLog, SystemSetting, BroadcastNotification

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json

User = get_user_model()

class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'admin_panel/dashboard.html'

    def test_func(self):
        return self.request.user.is_staff

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['active_tab'] = self.request.GET.get('tab', 'dashboardTab')
        context['users'] = User.objects.order_by('-date_joined')[:20]
        context['total_users'] = User.objects.count()
        context['circuits'] = GeneratedCircuit.objects.order_by('-created_at')[:20]
        context['total_circuits'] = GeneratedCircuit.objects.count()
        context['simulations'] = QuantumSimulation.objects.order_by('-created_at')[:20]
        context['total_simulations'] = QuantumSimulation.objects.count()
        context['courses'] = Course.objects.all()
        context['reports'] = GeneratedReport.objects.order_by('-created_at')[:20]
        context['recent_broadcasts'] = BroadcastNotification.objects.order_by('-created_at')[:15]
        context['system_logs'] = SystemLog.objects.order_by('-timestamp')[:50]
        context['settings'] = SystemSetting.objects.all()
        return context

@method_decorator(csrf_exempt, name='dispatch')
class SaveSystemSettingsAPIView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except Exception:
            data = request.POST.dict()

        saved_keys = []
        for key, value in data.items():
            if key and value is not None:
                SystemSetting.objects.update_or_create(
                    key=key,
                    defaults={'value': str(value)}
                )
                saved_keys.append(key)

        SystemLog.objects.create(
            user=request.user if request.user.is_authenticated else None,
            category='SETTINGS',
            action=f"Updated system settings keys: {', '.join(saved_keys)}"
        )

        return JsonResponse({
            'status': 'success',
            'message': 'System settings saved to database successfully!',
            'saved_keys': saved_keys
        })

@method_decorator(csrf_exempt, name='dispatch')
class SendBroadcastAPIView(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except Exception:
            data = request.POST.dict()

        subject = data.get('subject', '').strip() or 'System Announcement'
        message = data.get('message', '').strip() or 'No content provided.'
        target = data.get('target', 'All Registered Users')

        broadcast = BroadcastNotification.objects.create(
            subject=subject,
            message=message,
            target=target,
            created_by=request.user if (request.user and request.user.is_authenticated) else None
        )

        log_entry = SystemLog.objects.create(
            user=request.user if (request.user and request.user.is_authenticated) else None,
            category='BROADCAST',
            action=f"[{target}] Subject: {subject} | Details: {message}"
        )

        return JsonResponse({
            'status': 'success',
            'message': 'System broadcast dispatched and saved to database!',
            'subject': subject,
            'content': message,
            'target': target,
            'timestamp': broadcast.created_at.strftime('%Y-%m-%d %H:%M')
        })

@method_decorator(csrf_exempt, name='dispatch')
class ProvisionUserAPIView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except Exception:
            data = request.POST.dict()

        username = data.get('username')
        email = data.get('email')
        role = data.get('role', 'Researcher')
        password = data.get('password', '').strip() or 'QuantumDefaultPassword2026!'

        if not username or not email:
            return JsonResponse({'status': 'error', 'message': 'Username and email are required.'}, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({'status': 'error', 'message': f'User {username} already exists.'}, status=400)

        is_staff = role in ['Staff / Admin', 'Superadmin']
        is_superuser = (role == 'Superadmin')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_staff=is_staff,
            is_superuser=is_superuser
        )

        SystemLog.objects.create(
            user=request.user if request.user.is_authenticated else None,
            category='USER_PROVISION',
            action=f"Provisioned new user account: {username} ({role})"
        )

        return JsonResponse({
            'status': 'success',
            'message': f'User {username} provisioned successfully in database!',
            'user_id': user.id,
            'username': user.username,
            'email': user.email,
            'role': role
        })

@method_decorator(csrf_exempt, name='dispatch')
class CreateCourseAPIView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except Exception:
            data = request.POST.dict()

        title = data.get('title')
        category = data.get('category', 'Quantum Computing')
        description = data.get('description', '')

        if not title:
            return JsonResponse({'status': 'error', 'message': 'Course title is required.'}, status=400)

        course = Course.objects.create(
            title=title,
            category=category,
            description=description
        )

        SystemLog.objects.create(
            user=request.user if request.user.is_authenticated else None,
            category='COURSE',
            action=f"Published new learning course: {title}"
        )

        return JsonResponse({
            'status': 'success',
            'message': f'Course "{title}" published to database!',
            'course_id': course.id,
            'title': course.title,
            'category': course.category,
            'description': course.description
        })

@method_decorator(csrf_exempt, name='dispatch')
class GenerateReportAPIView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except Exception:
            data = request.POST.dict()

        title = data.get('title', 'Quantum Telemetry Report')
        report_type = data.get('report_type', 'circuit')
        format_type = data.get('format_type', 'PDF')

        report = GeneratedReport.objects.create(
            user=request.user if request.user.is_authenticated else None,
            title=title,
            report_type=report_type,
            format_type=format_type
        )

        SystemLog.objects.create(
            user=request.user if request.user.is_authenticated else None,
            category='REPORT',
            action=f"Generated executive telemetry report: {title} ({format_type})"
        )

        return JsonResponse({
            'status': 'success',
            'message': f'Report "{title}" generated and saved to database successfully!',
            'report_id': report.id,
            'title': report.title,
            'format_type': report.format_type
        })
