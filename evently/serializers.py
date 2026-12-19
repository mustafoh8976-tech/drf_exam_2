from rest_framework.serializers import ModelSerializer
from .models import *


class CategorySerializer(ModelSerializer):
    class Meta:
        models = Category
        fields = '__all__'

class RequestSerializer(ModelSerializer):
    class Meta:
        models = Request
        fields = '__all__'
        
class Eventsserializer(ModelSerializer):
    class Meta:
        models = Events
        read_only_fields = '__all__'
        