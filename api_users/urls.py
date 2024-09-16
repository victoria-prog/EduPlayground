from django.urls import include, path
from rest_framework.routers import SimpleRouter
from . import views

app_name = 'api_users'

router = SimpleRouter()
router.register(r'users', views.CustomUserViewSet, basename='users')
urlpatterns = [

    path('token/logout/', views.delete_token, name='logout'),
    path('token/refresh/', views.CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('token/login/', views.CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('users/me/', views.me, name='me'),
    path('', include(router.urls)),

]

