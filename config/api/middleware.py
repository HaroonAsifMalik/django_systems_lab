"""
API versioning middleware.
"""

from config.api.utils.versioning import get_api_version, validate_version, VersionNotSupported


class APIVersionMiddleware:
    """
    Middleware to detect and validate API version from requests.

    Adds api_version attribute to request object.
    """

    def __init__(self, get_response):
        """Initialize middleware."""
        self.get_response = get_response

    def __call__(self, request):
        """Process request and add API version."""
        # Only process API requests
        if request.path.startswith('/api/'):
            try:
                api_version = get_api_version(request)
                
                # Validate version
                if not validate_version(api_version):
                    from rest_framework.response import Response
                    from rest_framework import status
                    return Response(
                        {
                            'error': 'Unsupported API version',
                            'requested_version': str(api_version),
                            'supported_versions': [
                                'v1', 'v2'
                            ],
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )
                
                # Add version to request
                request.api_version = api_version
            except Exception:
                # If version detection fails, use default
                from config.api.utils.versioning import DEFAULT_VERSION
                request.api_version = DEFAULT_VERSION

        response = self.get_response(request)
        return response

