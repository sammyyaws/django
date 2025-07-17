from rest_framework import serializers
from Rest_api.models import Data1

class Data1Serializer(serializers.ModelSerializer):
    class Meta:
        model =Data1
        fields="__all__"