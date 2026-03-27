from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods


def home(request):
    """Vista de inicio"""
    return JsonResponse({
        'mensaje': 'Bienvenido al home',
        'app': 'generales'
    })


def detalles(request):
    """Vista que retorna detalles"""
    return JsonResponse({
        'id': 1,
        'nombre': 'Ejemplo',
        'descripcion': 'Esta es una vista de ejemplo'
    })


def listado(request):
    """Vista que retorna un listado"""
    items = [
        {'id': 1, 'nombre': 'Item 1'},
        {'id': 2, 'nombre': 'Item 2'},
        {'id': 3, 'nombre': 'Item 3'},
    ]
    return JsonResponse({'items': items})


@require_http_methods(["POST"])
def crear(request):
    """Vista para crear algo"""
    return JsonResponse({
        'status': 'creado',
        'mensaje': 'Elemento creado exitosamente'
    }, status=201)
