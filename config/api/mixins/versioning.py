"""
Mixins for version-aware API components.
"""

from ..utils.versioning import APIVersion


class VersionedSerializerMixin:
    """Mixin for version-aware serializers."""

    version_serializers = {}  # {version_string: serializer_class}

    def get_versioned_serializer_class(self, version: APIVersion):
        """
        Get serializer class for specific version.

        Args:
            version: API version

        Returns:
            Serializer class
        """
        version_str = str(version)

        # Check exact version match
        if version_str in self.version_serializers:
            return self.version_serializers[version_str]

        # Check major version match (v1.x.x uses v1.0.0 serializer)
        major_version_str = f"v{version.major}.0.0"
        if major_version_str in self.version_serializers:
            return self.version_serializers[major_version_str]

        # Default: use base serializer
        return self.serializer_class


class VersionedViewMixin:
    """Mixin for version-aware views."""

    version_serializers = {}  # {version_string: serializer_class}
    version_permissions = {}  # {version_string: permission_class}
    version_pagination = {}  # {version_string: pagination_class}

    def get_versioned_serializer_class(self, version: APIVersion):
        """Get serializer class for version."""
        version_str = str(version)

        if version_str in self.version_serializers:
            return self.version_serializers[version_str]

        major_version_str = f"v{version.major}.0.0"
        if major_version_str in self.version_serializers:
            return self.version_serializers[major_version_str]

        return self.serializer_class

    def get_versioned_permission_classes(self, version: APIVersion):
        """Get permission classes for version."""
        version_str = str(version)

        if version_str in self.version_permissions:
            return self.version_permissions[version_str]

        major_version_str = f"v{version.major}.0.0"
        if major_version_str in self.version_permissions:
            return self.version_permissions[major_version_str]

        return self.permission_classes

    def get_versioned_pagination_class(self, version: APIVersion):
        """Get pagination class for version."""
        version_str = str(version)

        if version_str in self.version_pagination:
            return self.version_pagination[version_str]

        major_version_str = f"v{version.major}.0.0"
        if major_version_str in self.version_pagination:
            return self.version_pagination[major_version_str]

        return self.pagination_class

