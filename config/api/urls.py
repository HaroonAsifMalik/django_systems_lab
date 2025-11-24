"""
API URL configuration with version routing.
"""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import health_check
from .base.views import VersionInfoView
from .routers import get_version_urlpatterns

# Create a router for non-versioned endpoints
router = DefaultRouter()

# Register your ViewSets here (non-versioned)
# Example:
# from .views import YourModelViewSet
# router.register(r'your-models', YourModelViewSet, basename='your-model')

urlpatterns = [
    # Explicit version routes (most specific first)
    path('v1/', include('config.api.v1.urls'), name='api-v1'),
    path('v2/', include('config.api.v2.urls'), name='api-v2'),
    
    # Version info endpoint (shows all supported versions)
    path('version/', VersionInfoView.as_view(), name='api-version-info'),
    
    # Health check (non-versioned, defaults to latest)
    path('health/', health_check, name='api-health'),
    
    # Router URLs (non-versioned)
    path('', include(router.urls)),
]
