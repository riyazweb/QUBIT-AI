# users/forms.py

"""Forms for the users app using django-crispy-forms."""

from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm, SetPasswordForm
from django.contrib.auth import get_user_model
from .models import Profile

CustomUser = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("username", "email", "first_name", "last_name", "profile_picture")
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.update({"class": "form-control"})


class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.update({"class": "form-control"})


class CustomPasswordResetForm(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].widget.attrs.update({"class": "form-control"})


class CustomSetPasswordForm(SetPasswordForm):
    def __init__(self, user, *args, **kwargs):
        super().__init__(user, *args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].widget.attrs.update({"class": "form-control"})


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("researcher_role", "research_focus", "ibm_q_api_token", "preferred_backend", "transpiler_level", "bio", "avatar", "theme")
        widgets = {
            'researcher_role': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Senior Quantum Algorithms Researcher'}),
            'research_focus': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. VQE, QAOA & Quantum Error Correction'}),
            'ibm_q_api_token': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter your IBM Quantum API Token'}),
            'preferred_backend': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. ibm_brisbane (127 Qubits)'}),
            'transpiler_level': forms.Select(choices=[(1, 'Level 1 - Basic Transpilation'), (2, 'Level 2 - Standard Gate Collapse'), (3, 'Level 3 - Maximum PassManager Optimization')], attrs={'class': 'form-select'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe your quantum research interests, algorithms, and active projects...'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control'}),
            'theme': forms.Select(choices=[('light', 'Light Mode'), ('dark', 'Dark Mode')], attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.fields:
            if field_name != "avatar":
                self.fields[field_name].widget.attrs.update({"class": "form-control"})
