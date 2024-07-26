from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .permissions import IsOwnerOrAuthenticated
from .serializers import (UserCreateSerializer,
                          UserReadSerializer)
from django.contrib.auth import get_user_model


User = get_user_model()


class CustomUserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    permissions_classes = [AllowAny, IsOwnerOrAuthenticated]

    def get_serializer_class(self):
        if self.action in ['create']:
            return UserCreateSerializer
        return UserReadSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    instance = request.user
    serializer = UserReadSerializer(instance, context={'request': request})
    return Response(serializer.data)


@api_view(['POST'])
def delete_token(request):
    request.user.auth_token.delete()
    data = {
        "message": "You have successfully logged out.",
    }
    return Response(data, status=status.HTTP_204_NO_CONTENT)