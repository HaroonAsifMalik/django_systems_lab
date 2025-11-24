"""
Base pagination classes for API versioning.
"""

from rest_framework.pagination import PageNumberPagination


class BasePagination(PageNumberPagination):
    """Base pagination with version awareness."""

    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100

    def get_paginated_response(self, data):
        """Add version info to paginated response."""
        response = super().get_paginated_response(data)
        if hasattr(self.request, "api_version"):
            response.data["api_version"] = str(self.request.api_version)
        return response

