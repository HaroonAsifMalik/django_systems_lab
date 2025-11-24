"""
API Version 2 views.
"""

from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from ..base.views import BaseAPIView

from ..utils.versioning import SUPPORTED_VERSIONS, LATEST_VERSION


class HealthCheckView(BaseAPIView):
    """Health check endpoint for v2 API."""

    permission_classes = [AllowAny]

    def get(self, request):
        """
        Health check endpoint.

        Returns API status and version information.
        """
        return Response(
            {
                'status': 'healthy',
                'message': 'Django REST Framework API v2 is operational',
                'version': str(request.api_version),
                'timestamp': request.META.get('HTTP_DATE', ''),
            },
            status=status.HTTP_200_OK,
        )


class VersionInfoView(BaseAPIView):
    """Version information endpoint for v2 API."""

    permission_classes = [AllowAny]

    def get(self, request):
        """Return v2 API version information."""
        return Response(
            {
                'current_version': str(request.api_version),
                'supported_versions': [str(v) for v in SUPPORTED_VERSIONS],
                'latest_version': str(LATEST_VERSION),
                'version_info': {
                    'major': request.api_version.major,
                    'minor': request.api_version.minor,
                    'patch': request.api_version.patch,
                },
            },
            status=status.HTTP_200_OK,
        )

