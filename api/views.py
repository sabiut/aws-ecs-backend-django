from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse


@api_view(['GET'])
def health_check(request):
    """Health check endpoint for load balancer"""
    return Response({
        'status': 'healthy',
        'message': 'Django backend is running'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def api_root(request):
    """API root endpoint"""
    return Response({
        'message': 'Welcome to Django REST API',
        'version': '1.0.0',
        'endpoints': {
            'health': '/health/',
            'api': '/api/',
        }
    })


def simple_health(request):
    """Simple health check for Docker/ECS"""
    return JsonResponse({'status': 'healthy'})