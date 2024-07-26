from rest_framework import serializers
from rest_framework.generics import get_object_or_404
from djoser.serializers import UserSerializer
from django.contrib.auth import get_user_model

User = get_user_model()


class UserCreateSerializer(UserSerializer):
    class Meta:
        model = User
        fields = [
            'email', 'name', 'password'
        ]
        extra_kwargs = {
            'password': {
                'write_only': True
            }
        }

    def create(self, validated_data):
        name = self.validated_data.get('name')
        if not name:
            raise serializers.ValidationError('Please provide your name')
        email = self.validated_data.get('email')
        if not email:
            raise serializers.ValidationError('Please provide your email address')
        password = self.validated_data.get('password')
        user_obj = User(
            name=name,
            email=email,
        )
        user_obj.set_password(password)
        user_obj.save()
        return user_obj


class UserReadSerializer(UserSerializer):
    class Meta:
        model = User
        fields = [
            'email', 'id', 'name'
        ]