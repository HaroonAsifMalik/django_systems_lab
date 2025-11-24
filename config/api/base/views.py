"""
Base view classes for API versioning.
"""

from rest_framework import viewsets, views
from rest_framework.response import Response

from ..utils.versioning import get_api_version


class BaseAPIView(views.APIView):
    """Base API view with version awareness."""

    def dispatch(self, request, *args, **kwargs):
        """Add version to request."""
        request.api_version = get_api_version(request)
        return super().dispatch(request, *args, **kwargs)

    def get_serializer_class(self):
        """Get version-specific serializer class."""
        serializer_class = super().get_serializer_class()
        if hasattr(self, "get_versioned_serializer_class"):
            return self.get_versioned_serializer_class(request.api_version)
        return serializer_class


class BaseViewSet(viewsets.ModelViewSet):
    """Base ViewSet with version awareness."""

    def dispatch(self, request, *args, **kwargs):
        """Add version to request."""
        request.api_version = get_api_version(request)
        return super().dispatch(request, *args, **kwargs)

    def get_serializer_class(self):
        """Get version-specific serializer class."""
        serializer_class = super().get_serializer_class()
        if hasattr(self, "get_versioned_serializer_class"):
            return self.get_versioned_serializer_class(request.api_version)
        return serializer_class

    def list(self, request, *args, **kwargs):
        """List with version info in response."""
        response = super().list(request, *args, **kwargs)
        response.data["api_version"] = str(request.api_version)
        return response

    def retrieve(self, request, *args, **kwargs):
        """Retrieve with version info in response."""
        response = super().retrieve(request, *args, **kwargs)
        response.data["api_version"] = str(request.api_version)
        return response


class VersionInfoView(BaseAPIView):
    """View to return API version information."""

    permission_classes = []  # Public endpoint

    def get(self, request):
        """Return API version information."""
        from ..utils.versioning import SUPPORTED_VERSIONS, LATEST_VERSION

        return Response(
            {
                "current_version": str(request.api_version),
                "supported_versions": [str(v) for v in SUPPORTED_VERSIONS],
                "latest_version": str(LATEST_VERSION),
            }
        )

