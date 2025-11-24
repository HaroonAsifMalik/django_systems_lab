"""
API Version 2 URL configuration.
"""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import HealthCheckView, VersionInfoView

# Create router for v2 API
router = DefaultRouter()

# Register v2 ViewSets here
# Example:
# from .views import YourModelViewSet
# router.register(r'your-models', YourModelViewSet, basename='v2-your-model')

urlpatterns = [
    path('health/', HealthCheckView.as_view(), name='v2-health'),
    path('version/', VersionInfoView.as_view(), name='v2-version'),
    path('', include(router.urls)),
]

