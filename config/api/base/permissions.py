"""
Base permission classes for API versioning.
"""

from rest_framework import permissions

from ..utils.versioning import validate_version, VersionNotSupported, get_api_version


class BasePermission(permissions.BasePermission):
    """Base permission with version awareness."""

    def has_permission(self, request, view):
        """Check permission with version validation."""
        api_version = get_api_version(request)

        # Validate version
        if not validate_version(api_version):
            raise VersionNotSupported(
                detail=f"API version {api_version} is not supported."
            )

        # Call version-specific permission check
        if hasattr(self, "has_version_permission"):
            return self.has_version_permission(request, view, api_version)

        return True


class VersionedPermission(BasePermission):
    """Permission that varies by API version."""

    # Define version-specific permissions
    # Format: {version_string: permission_class}
    version_permissions = {}

    def has_version_permission(self, request, view, api_version):
        """Check permission based on version."""
        version_str = str(api_version)

        # Check exact version match
        if version_str in self.version_permissions:
            permission_class = self.version_permissions[version_str]
            permission = permission_class()
            return permission.has_permission(request, view)

        # Check major version match (v1.x.x uses v1.0.0 permissions)
        major_version_str = f"v{api_version.major}.0.0"
        if major_version_str in self.version_permissions:
            permission_class = self.version_permissions[major_version_str]
            permission = permission_class()
            return permission.has_permission(request, view)

        # Default: use base permission
        return True

