"""
Development settings – imports base and forces DEBUG=True.
"""
from .base import *

# Override any production defaults for local development
DEBUG = True
