from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.routers import SimpleRouter
from . import views

app_name = 'users'

router = SimpleRouter()
router.register(r'users', views.CustomUserViewSet, basename='users')
urlpatterns = [

    path('token/logout/', views.delete_token),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('token/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('users/me/', views.me, name='me'),
    path('', include(router.urls)),

]

