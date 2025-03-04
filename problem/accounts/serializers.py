from rest_framework import serializers
from .models import PlayList

from django.contrib.auth import get_user_model


User = get_user_model()


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', )

# 8. PlayList Create
class PlayListSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayList
        fields = '__all__'
        read_only_fields = ('user', 'songs', )