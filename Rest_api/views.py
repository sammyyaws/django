from django.shortcuts import render
from django.http import JsonResponse
from Rest_api.models import Data1
from Rest_api.serializers import Data1Serializer
from rest_framework import response
from rest_framework.decorators import api_view
from rest_framework import status

@api_view(["GET"])
def Rest(request):
    if request.method == "GET":
        GetData=Data1.objects.all().values()
        serial=Data1Serializer(GetData, many=True)
        return response.Response(serial.data,status=status.HTTP_200_OK)