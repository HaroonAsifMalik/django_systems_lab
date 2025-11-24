"""
API Version 2 serializers.
"""

from rest_framework import serializers

from ..base.serializers import BaseModelSerializer, BaseSerializer


# Example v2 serializers (may have different fields than v1):
# class YourModelV2Serializer(BaseModelSerializer):
#     """Serializer for YourModel in v2 API."""
#
#     # v2 might have additional fields or different structure
#     class Meta:
#         model = YourModel
#         fields = ['id', 'field1', 'field2', 'field3', 'created_at', 'updated_at']
#         read_only_fields = ['id', 'created_at', 'updated_at']

