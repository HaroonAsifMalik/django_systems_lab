"""
Base serializer classes for API versioning.
"""

from rest_framework import serializers


class BaseSerializer(serializers.Serializer):
    """Base serializer with version awareness."""

    def __init__(self, *args, **kwargs):
        """Initialize serializer with version context."""
        self.api_version = kwargs.pop("api_version", None)
        super().__init__(*args, **kwargs)


class BaseModelSerializer(serializers.ModelSerializer):
    """Base model serializer with version awareness."""

    def __init__(self, *args, **kwargs):
        """Initialize serializer with version context."""
        self.api_version = kwargs.pop("api_version", None)
        super().__init__(*args, **kwargs)

    def get_fields(self):
        """Get fields based on API version."""
        fields = super().get_fields()
        if self.api_version and hasattr(self, "get_versioned_fields"):
            return self.get_versioned_fields(fields, self.api_version)
        return fields

