from drf_yasg import openapi

token_create_response = openapi.Response(
    description="Token Create Response",
    schema=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'access_token': openapi.Schema(type=openapi.TYPE_STRING, description='Access token'),
            'refresh_token': openapi.Schema(type=openapi.TYPE_STRING, description='Refresh token')
        }
    )
)

token_refresh_response = openapi.Response(
    description="Token Refresh Response",
    schema=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'access_token': openapi.Schema(type=openapi.TYPE_STRING, description='Access token'),
        }
    )
)

token_delete_response = openapi.Response(
    description="Logout Response",
    schema=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            'message': openapi.Schema(type=openapi.TYPE_STRING, description='Status message')
        }
    )
)

