from .models import Category, Events, Request
from .serializers import CategorySerializer, EventsSerializer, RequestSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from rest_framework.exceptions import ValidationError, PermissionDenied
from accounts.models import get_role


def check_organizer(user):
    if get_role(user) not in ('organizer', 'admin'):
        raise PermissionDenied('только организатор или админ может это делать')


class CategoryViewSets(ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    def perform_create(self, serializer):
        check_organizer(self.request.user)
        serializer.save()
        
    def perform_update(self, serializer):
        check_organizer(self.request.user)
        serializer.save()
        
    def perform_destroy(self, instance):
        check_organizer(self.request.user)
        instance.delete()


class EventsViewSets(ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Events.objects.all()
    serializer_class = EventsSerializer
    def perform_create(self, serializer):
        check_organizer(self.request.user)
        serializer.save()
        
    def perform_update(self, serializer):
        check_organizer(self.request.user)
        serializer.save()
        
    def perform_destroy(self, instance):
        check_organizer(self.request.user)
        instance.delete()


class RequestViewSets(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = RequestSerializer
    http_method_names = ['get', 'post', 'delete', 'head', 'options']
    def get_queryset(self):
        if get_role(self.request.user) == 'admin':
            return Request.objects.all()
        return Request.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        event = serializer.validated_data['event']
        if Request.objects.filter(user=self.request.user, event=event).exists():
            raise ValidationError({'error': 'вы уже подали заявку на это мероприятие'})
        if event.count_billet <= 0:
            raise ValidationError({'error': 'билетов не осталось'})
        serializer.save(user=self.request.user)
        event.count_billet -= 1
        event.save()

    def perform_destroy(self, instance):
        event = instance.event
        event.count_billet += 1
        event.save()
        instance.delete()