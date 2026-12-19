from rest_framework.response import Response 
from rest_framework.views import APIView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from .serializers import *
from rest_framework.viewsets import ModelViewSet



class CreateShowRequest(ModelViewSet):
    permission_classes = ['IsAuthenticated']
    queryset = Request.objects.all()
    serializer_class = RequestSerializer


class DeleteUpdateRequest(ModelViewSet):
    permission_classes = ['IsAuthenticated']
    queryset = Request.objects.all()
    serializer_class = RequestSerializer
    
    
class CategoryCreateShow(ModelViewSet):
    permission_classes = ['IsAuthenticated']
    queryset = Request.objects.all()
    serializer_class = CategorySerializer



class CategoryDeleteUpdate(ModelViewSet):
    permission_classes = ['IsAuthenticated']
    queryset = Request.objects.all()
    serializer_class = CategorySerializer
    
   
    
class EventsCreateShow(ModelViewSet):
    permission_classes = ['IsAuthenticated']
    queryset = Request.objects.all()
    serializer_class = Eventsserializer




class EventsDeleteUpdate(ModelViewSet):
    permission_classes = ['IsAuthenticated']
    queryset = Request.objects.all()
    serializer_class = Eventsserializer
    
    
    
    