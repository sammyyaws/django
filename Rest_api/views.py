from django.shortcuts import render
from django.http import JsonResponse
from Rest_api.models import Data1


def Rest(request):
    Data=Data1.objects.all().values()
    print(Data)
    return JsonResponse(Data, safe=False)