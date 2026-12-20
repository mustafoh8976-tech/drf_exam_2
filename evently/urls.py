from rest_framework.routers import DefaultRouter
from django.contrib import admin
from django.urls import path, include
from .views import *



router = DefaultRouter()
router.register('category', CategoryViewSets)
router.register('evently', EventsViewSets)
router.register('request', RequestViewSets, basename='request')

urlpatterns = router.urls