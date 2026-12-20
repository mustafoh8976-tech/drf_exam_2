from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *

urlpatterns = [
    path('register/', register_api_view, name='register'),
    path('login/', login_api_view, name='login'),
    path('logout/', logout_api_view, name='logout_api_view'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]