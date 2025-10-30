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
from django.http import Http404
from rest_framework.response import Response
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
            return Response(serial.data,status=status.HTTP_201_CREATED)
        return Response(serial.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET","PUT","DELETE"])
def RestSingle(request,pk):
   try:
       GetSingleData=Data1.objects.get(pk=pk)
   except Data1.DoesNotExist:
         return response.Response(status=status.HTTP_404_NOT_FOUND )
   if request.method =="GET":
       serial=Data1Serializer(GetSingleData)
       return Response(serial.data,status=status.HTTP_200_OK)
   elif request.method=="PUT":
       serial=Data1Serializer(GetSingleData,data=request.data)
       if serial.is_valid():
           serial.save()
           return Response(status=status.HTTP_200_OK)
       else:
           return response.Response(status=status.HTTP_400_BAD_REQUEST)
   elif request.method=="DELETE":
       Data1.delete()
       return Response(status=status.HTTP_204_NO_CONTENT)
   


   ############class Based views

class Employee(APIView):
    def get(self,request):
     employeesdata=EmpData.objects.all().values()
     serializer=EmployeeSerializer(employeesdata,many=True)
     return Response(serializer.data,status=status.HTTP_200_OK)
    def post(self, request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            Response(status=status.HTTP_200_OK)
        Response(status=status.HTTP_400_BAD_REQUEST)

##single data endpoint

class Employeeinfo(APIView):
    def get_object(self,pk): 
       try:
          return EmpData.objects.get(pk=pk)
       except EmpData.DoesNotExist:
           raise Http404
    def get(self,request,pk):
         employeedata=self.get_object(pk)
         serializer=EmployeeSerializer(employeedata)
         return Response(serializer.data,status=status.HTTP_200_OK)
    def put(self,request,pk):
        employee=self.get_object(pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        employee=self.get_object(pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

