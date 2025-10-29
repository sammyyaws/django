from django.shortcuts import render
from django.http import JsonResponse
from Rest_api.models import Data1
from Rest_api.serializers import Data1Serializer
from rest_framework import response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from Rest_api.serializers import EmployeeSerializer
from  Employee.models import EmpData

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

@api_view(["GET","PUT","DELETE"])
def RestSingle(request,pk):
   try:
       GetSingleData=Data1.objects.get(pk=pk)
   except Data1.DoesNotExist:
         return response.Response(status=status.HTTP_404_NOT_FOUND )
   if request.method =="GET":
       serial=Data1Serializer(GetSingleData)
       return response.Response(serial.data,status=status.HTTP_200_OK)
   elif request.method=="PUT":
       serial=Data1Serializer(GetSingleData,data=request.data)
       if serial.is_valid():
           serial.save()
           return response.Response(status=status.HTTP_200_OK)
       else:
           return response.Response(status=status.HTTP_400_BAD_REQUEST)
   elif request.method=="DELETE":
       Data1.delete()
       return response.Response(status=status.HTTP_204_NO_CONTENT)
   

class Employee(APIView):
    def GET(self,request):
     employeedata=EmpData.objects.all().values()
     serializer=EmployeeSerializer(employeedata,many=True)
     return response.Response(serializer.data,status=status.HTTP_200_OK)
    def POST(self, request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            response.Response(status=status.HTTP_200_OK)
        response.Response(status=status.HTTP_400_BAD_REQUEST)