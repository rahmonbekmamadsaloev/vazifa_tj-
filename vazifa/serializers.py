from rest_framework import serializers
from .models import *

class ResumeSerializers (serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = '__all__'


class VacancySerializers(serializers.ModelSerializer):
    class Meta :
     models = Vacancy
    fields = '__all__'

