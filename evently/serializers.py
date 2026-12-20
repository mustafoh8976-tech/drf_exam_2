from rest_framework.serializers import ModelSerializer

from .models import Category, Events, Request


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class EventsSerializer(ModelSerializer):
    class Meta:
        model = Events
        fields = '__all__'


class RequestSerializer(ModelSerializer):
    class Meta:
        model = Request
        fields = '__all__'
        read_only_fields = ['user', 'created_at']