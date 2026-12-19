from rest_framework.response import Response 
from rest_framework.decorators import api_view
from django.contrib.auth import authenticate , login, logout
from django.contrib.auth.models import User

@api_view(['POST'])
def register_api_view(request):
    email = request.data.get('username')
    password1 = request.data.get('password1')
    password2 = request.data.get('password2')
    
    if not email or not password1:
        return Response({'error':'вы не ввели пароль или email'})
    if password1 != password2:
        return Response({'error':'ваши пароли не совпадают'})
    user = User.objects.filter(email=email).first()
    if user:
        return Response({'error':'пользователь с таким email уже существует'})
    user = User.objects.create_user(email=email, password=password1)
    return Response({'message':'пользователь успешно зарегистрированы'})


@api_view(['POST'])
def login_api_view(request):
    email = request.data.get('username')
    password = request.data.get('password1')
    
    if not email or not password:
        return Response({'error':'вы не ввели пароль или email'})
    user = authenticate(request, email=email,password=password)
    
    if user is None:
        return Response({'error':'такой не существует'})
    login(request,user)
    return Response({'message':'вы успешно вошли'})


@api_view(['POST'])
def logout_api_view(request):
    logout()
    return Response({'вы успешно вышли с аккаунта'})

