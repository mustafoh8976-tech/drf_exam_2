from rest_framework.routers import DefaultRouter
from django.contrib import admin
from django.urls import path, include
from .views import *



router = DefaultRouter()
router.register('category_c_s', CategoryCreateShow)
router.register('category_d_u', CategoryDeleteUpdate)

router.register('evently_c_s', EventsCreateShow)
router.register('evently_d_u', EventsDeleteUpdate)

router.register('request_c_s', CreateShowRequest)
router.register('request_d_u', DeleteUpdateRequest)

