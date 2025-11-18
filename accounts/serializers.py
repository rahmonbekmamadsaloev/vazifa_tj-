from rest_framework import serializers 
from .models import CostumUser

class CostumUserSerializers (serializers.ModelSerializer):
    model = CostumUser
    fields = '__all__'



class LoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = CostumUser
        fields = ['id', 'username', 'email']


