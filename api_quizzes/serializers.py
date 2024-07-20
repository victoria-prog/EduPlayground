
from rest_framework import serializers
from .models import MySet

class SetSerializer(serializers.ModelSerializer):
    author = serializers.PrimaryKeyRelatedField(read_only=True, default=serializers.CurrentUserDefault())
    class Meta:
        model = MySet
        fields = ('id', 'name', 'author',)