from django.core.exceptions import ObjectDoesNotExist
from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .permissions import IsOwnerOrAuthenticated
from .serializers import (UserCreateSerializer,
                          UserReadSerializer)
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_yasg.utils import swagger_auto_schema
from docs.token_schema_swagger import token_create_response, token_refresh_response, token_delete_response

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


class CustomTokenObtainPairView(TokenObtainPairView):
    @swagger_auto_schema(responses={200: token_create_response})
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class CustomTokenRefreshView(TokenRefreshView):
    @swagger_auto_schema(responses={200: token_refresh_response})
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


@swagger_auto_schema(methods=['post'], responses={204: token_delete_response})
@api_view(['POST'])
def delete_token(request):
    try:
        request.user.auth_token.delete()
    except (AttributeError, ObjectDoesNotExist):
        pass
    data = {
        "message": "You have successfully logged out.",
    }
    return Response(data, status=status.HTTP_204_NO_CONTENT)
