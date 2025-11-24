"""
API Version 1 URL configuration.
"""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import HealthCheckView, VersionInfoView

# Create router for v1 API
router = DefaultRouter()

# Register v1 ViewSets here
# Example:
# from .views import YourModelViewSet
# router.register(r'your-models', YourModelViewSet, basename='v1-your-model')

urlpatterns = [
    path('health/', HealthCheckView.as_view(), name='v1-health'),
    path('version/', VersionInfoView.as_view(), name='v1-version'),
    path('', include(router.urls)),
]

