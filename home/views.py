from django.shortcuts import render
from django.views.generic import TemplateView

class LandingView(TemplateView):
    template_name = 'home/landing.html'

class PricingView(TemplateView):
    template_name = 'home/pricing.html'

class AboutView(TemplateView):
    template_name = 'home/about.html'

class AlgorithmsView(TemplateView):
    template_name = 'home/algorithms.html'

class SimulatorView(TemplateView):
    template_name = 'home/simulator.html'

class LearningView(TemplateView):
    template_name = 'home/learning.html'
