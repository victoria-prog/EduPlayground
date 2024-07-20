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
        print(validated_data)
        name = self.validated_data['name']
        email = self.validated_data['email']
        password = self.validated_data['password']
        user_obj = User(
            name=name,
            email=email,
        )
        user_obj.set_password(password)
        user_obj.save()
        print(user_obj)
        print(User.objects.all())
        print(User.objects.all())
        return user_obj


class UserReadSerializer(UserSerializer):
    class Meta:
        model = User
        fields = [
            'email', 'id', 'name'
        ]


class UserGetTokenSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')
        if email and password:
            user = get_object_or_404(User, email=email)
            if not user:
                msg = 'Incorrect credentials'
                raise serializers.ValidationError(msg, code='authorization')
        else:
            msg = 'Email and password are required'
            raise serializers.ValidationError(msg, code='authorization')
        data['user'] = user
        return data
