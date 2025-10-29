from rest_framework import serializers
from Rest_api.models import Data1
from Employee.models import EmpData
class Data1Serializer(serializers.ModelSerializer):
    class Meta:
        model =Data1
        fields="__all__"


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model=EmpData
        fields="__all__"