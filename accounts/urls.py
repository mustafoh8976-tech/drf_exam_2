from django.urls import path
from .views import *

urlpatterns = [
    path('register/',register_api_view,name='register'),
    path('login/',login_api_view,name='login'),
    path('logout/',logout_api_view,name='logout_api_view'),
]
