from django.shortcuts import render
from django.http import JsonResponse
from Rest_api.models import Data1
from Rest_api.serializers import Data1Serializer
from rest_framework import response
from rest_framework.decorators import api_view
from rest_framework import status

@api_view(["GET","POST"])
def Rest(request):
    if request.method == "GET":
        GetData=Data1.objects.all().values()
        serial=Data1Serializer(GetData, many=True)
        return response.Response(serial.data,status=status.HTTP_200_OK)
    elif request.method=="POST":
        serial=Data1Serializer(data=request.data)
        if serial.is_valid():
            serial.save()
            return response.Response(serial.data,status=status.HTTP_201_CREATED)
        return response.Response(serial.errors,status=status.HTTP_400_BAD_REQUEST)