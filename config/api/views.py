"""
API views for Django Systems Lab.
"""

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """
    Health check endpoint.
    
    Returns:
        Response: API status information
    """
    return Response(
        {
            'status': 'healthy',
            'message': 'Django REST Framework is configured and working',
        },
        status=status.HTTP_200_OK,
    )

