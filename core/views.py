import django
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render


def inicio(request):
    banco = settings.DATABASES['default']['ENGINE'].rsplit('.', 1)[-1]
    return render(request, 'inicio.html', {'django': django.get_version(), 'banco': banco})


def saude(request):
    return JsonResponse({'ok': True})
