from djoser.views import UserViewSet
from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import action, api_view
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .permissions import IsOwnerOrAuthenticated
from .serializers import (UserCreateSerializer, UserGetTokenSerializer,
                          UserReadSerializer)
from django.contrib.auth import get_user_model

User = get_user_model()


class CustomUserViewSet(UserViewSet):
    queryset = User.objects.all()
    permission_classes = (AllowAny, IsOwnerOrAuthenticated)

    def get_serializer_class(self):
        if self.action in ['create']:
            return UserCreateSerializer
        return UserReadSerializer


@action(detail=False, methods=['get'],
        permission_classes=[IsAuthenticated])
def me(self, request):
    instance = self.request.user
    serializer = UserReadSerializer(instance, context={'request': request})
    return Response(serializer.data)


@api_view(['POST'])
def get_token(request):
    serializer = UserGetTokenSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
    token, created = Token.objects.get_or_create(user=user)
    return Response(
        {'auth_token': f'{token.key}'},
        status=status.HTTP_201_CREATED
    )
