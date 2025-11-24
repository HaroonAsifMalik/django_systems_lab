"""
Custom URL routing for API versioning.
"""

from django.urls import path, include
from django.conf import settings


def get_version_urlpatterns():
    """
    Get URL patterns for all API versions.

    Returns:
        List of URL patterns
    """
    patterns = []
    
    # Import version modules dynamically
    from .utils.versioning import SUPPORTED_VERSIONS
    
    for version in SUPPORTED_VERSIONS:
        version_str = f"v{version.major}"
        
        # Map version to its URL module
        if version.major == 1:
            patterns.append(
                path(f'{version_str}/', include('config.api.v1.urls'), name=f'api-{version_str}')
            )
        elif version.major == 2:
            patterns.append(
                path(f'{version_str}/', include('config.api.v2.urls'), name=f'api-{version_str}')
            )
        # Add more versions as needed
    
    return patterns

