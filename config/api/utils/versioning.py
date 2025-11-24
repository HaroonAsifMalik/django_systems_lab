"""
API versioning utilities and version detection.
"""

import re
from dataclasses import dataclass
from typing import Optional, Tuple
from rest_framework.exceptions import NotFound


@dataclass
class APIVersion:
    """Represents an API version."""

    major: int
    minor: int = 0
    patch: int = 0

    def __str__(self):
        """Return version as string."""
        return f"v{self.major}.{self.minor}.{self.patch}"

    def __repr__(self):
        """Return version representation."""
        return f"APIVersion(major={self.major}, minor={self.minor}, patch={self.patch})"

    def __eq__(self, other):
        """Compare versions."""
        if not isinstance(other, APIVersion):
            return False
        return (
            self.major == other.major
            and self.minor == other.minor
            and self.patch == other.patch
        )

    def __lt__(self, other):
        """Compare versions."""
        if not isinstance(other, APIVersion):
            return NotImplemented
        if self.major != other.major:
            return self.major < other.major
        if self.minor != other.minor:
            return self.minor < other.minor
        return self.patch < other.patch

    def __le__(self, other):
        """Compare versions."""
        return self == other or self < other

    def __gt__(self, other):
        """Compare versions."""
        return not self <= other

    def __ge__(self, other):
        """Compare versions."""
        return not self < other

    @classmethod
    def from_string(cls, version_string: str) -> "APIVersion":
        """
        Parse version string to APIVersion.

        Args:
            version_string: Version string like "v1", "v1.0", "v1.0.0"

        Returns:
            APIVersion instance

        Raises:
            ValueError: If version string is invalid
        """
        # Remove 'v' prefix if present
        version_string = version_string.lstrip("vV")

        # Parse version parts
        parts = version_string.split(".")
        if len(parts) > 3:
            raise ValueError(f"Invalid version format: {version_string}")

        try:
            major = int(parts[0])
            minor = int(parts[1]) if len(parts) > 1 else 0
            patch = int(parts[2]) if len(parts) > 2 else 0
        except ValueError as e:
            raise ValueError(f"Invalid version format: {version_string}") from e

        return cls(major=major, minor=minor, patch=patch)


class VersionNotSupported(NotFound):
    """Exception raised when API version is not supported."""

    default_detail = "API version not supported."
    default_code = "version_not_supported"


# Supported API versions
SUPPORTED_VERSIONS = [
    APIVersion(1, 0, 0),  # v1.0.0
    APIVersion(2, 0, 0),  # v2.0.0
    # Add new versions here as they are released
]

# Default API version
DEFAULT_VERSION = APIVersion(1, 0, 0)

# Latest API version
LATEST_VERSION = max(SUPPORTED_VERSIONS)

# Make SUPPORTED_VERSIONS available as class attribute for convenience
APIVersion.SUPPORTED_VERSIONS = SUPPORTED_VERSIONS
APIVersion.LATEST_VERSION = LATEST_VERSION
APIVersion.DEFAULT_VERSION = DEFAULT_VERSION


def parse_version_header(version_header: Optional[str]) -> Optional[APIVersion]:
    """
    Parse version from HTTP header.

    Supports formats:
    - "v1"
    - "v1.0"
    - "v1.0.0"
    - "application/vnd.api+json;version=1"
    - "application/vnd.api+json;version=1.0"

    Args:
        version_header: Version header value

    Returns:
        APIVersion instance or None
    """
    if not version_header:
        return None

    # Try direct version format (v1, v1.0, etc.)
    version_match = re.search(r"v?(\d+)(?:\.(\d+))?(?:\.(\d+))?", version_header, re.IGNORECASE)
    if version_match:
        major = int(version_match.group(1))
        minor = int(version_match.group(2)) if version_match.group(2) else 0
        patch = int(version_match.group(3)) if version_match.group(3) else 0
        return APIVersion(major=major, minor=minor, patch=patch)

    # Try Accept header format (application/vnd.api+json;version=1)
    accept_match = re.search(r"version=(\d+)(?:\.(\d+))?(?:\.(\d+))?", version_header, re.IGNORECASE)
    if accept_match:
        major = int(accept_match.group(1))
        minor = int(accept_match.group(2)) if accept_match.group(2) else 0
        patch = int(accept_match.group(3)) if accept_match.group(3) else 0
        return APIVersion(major=major, minor=minor, patch=patch)

    return None


def get_api_version(request) -> APIVersion:
    """
    Get API version from request.

    Checks in order:
    1. URL path parameter (e.g., /api/v1/...)
    2. HTTP Accept header (Accept: application/vnd.api+json;version=1)
    3. HTTP X-API-Version header (X-API-Version: v1)
    4. Default version

    Args:
        request: Django request object

    Returns:
        APIVersion instance
    """
    # Check URL path (handled by URL routing, but check request.resolver_match)
    if hasattr(request, "resolver_match") and request.resolver_match:
        url_kwargs = request.resolver_match.kwargs
        if "version" in url_kwargs:
            version_str = url_kwargs["version"]
            try:
                return APIVersion.from_string(version_str)
            except ValueError:
                pass

    # Check X-API-Version header
    version_header = request.META.get("HTTP_X_API_VERSION")
    if version_header:
        parsed = parse_version_header(version_header)
        if parsed:
            return parsed

    # Check Accept header
    accept_header = request.META.get("HTTP_ACCEPT", "")
    if accept_header:
        parsed = parse_version_header(accept_header)
        if parsed:
            return parsed

    # Return default version
    return DEFAULT_VERSION


def validate_version(version: APIVersion) -> bool:
    """
    Validate if version is supported.

    Args:
        version: APIVersion to validate

    Returns:
        True if supported, False otherwise
    """
    # Check exact match
    if version in SUPPORTED_VERSIONS:
        return True

    # Check major version match (v1.x.x is compatible with v1.0.0)
    for supported in SUPPORTED_VERSIONS:
        if version.major == supported.major:
            return True

    return False


def get_versioned_serializer_class(base_class, version: APIVersion):
    """
    Get version-specific serializer class.

    Args:
        base_class: Base serializer class name
        version: API version

    Returns:
        Serializer class for the version
    """
    # This will be implemented in version-specific modules
    # For now, return base class
    return base_class

