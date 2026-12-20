from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import Profile
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError



@api_view(['POST'])
def register_api_view(request):
    email = request.data.get('username')
    password1 = request.data.get('password1')
    password2 = request.data.get('password2')
    if not email or not password1:
        return Response({'error': 'вы не ввели пароль или email'}, status=400)
    if password1 != password2:
        return Response({'error': 'ваши пароли не совпадают'}, status=400)
    user = User.objects.filter(email=email).first()
    if user:
        return Response({'error': 'пользователь с таким email уже существует'}, status=400)
    user = User.objects.create_user(username=email, email=email, password=password1)
    Profile.objects.create(user=user, role='user')
    return Response({'message': 'пользователь успешно зарегистрирован'}, status=201)


@api_view(['POST'])
def login_api_view(request):
    email = request.data.get('username')
    password = request.data.get('password')
    if not email or not password:
        return Response({'error': 'вы не ввели пароль или email'}, status=400)
    user = authenticate(request, username=email, password=password)
    if user is None:
        return Response({'error': 'такой пользователь не существует'}, status=400)
    refresh = RefreshToken.for_user(user)
    return Response({
        'message': 'вы успешно вошли',
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    })


@api_view(['POST'])
def logout_api_view(request):
    refresh = request.data.get('refresh')
    if not refresh:
        return Response({'error': 'передайте refresh токен'}, status=400)
    try:
        RefreshToken(refresh).blacklist()
    except TokenError:
        return Response({'error': 'токен неверный или уже недействителен'}, status=400)
    return Response({'message': 'вы успешно вышли с аккаунта'})