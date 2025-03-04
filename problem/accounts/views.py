from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from .serializers import PlayListSerializer, UserListSerializer
from .models import PlayList
from artists.models import Song


from django.contrib.auth import get_user_model

User = get_user_model()

# Create your views here.
# 문제 07. user 전체 목록 조회 시 인증 권한 설정 (5점)
@permission_classes(['user_list'])
@authentication_classes(['token'])
@api_view(['GET'])
def users_list(request):
    users = User.objects.all()
    serializer = UserListSerializer(users, many=True)
    if IsAuthenticated:
        return Response(serializer.data)
    else:
        return Response(status=status.HTTP_401_UNAUTHORIZED)


# 문제 08. PlayList 객체 생성 (5점)
@api_view(['GET', 'POST'])
def playlist_list_create(request):
    if request.method == 'GET':
        playlists = PlayList.objects.filter(user=request.user)
        serialzer = PlayListSerializer(playlists, many=True)
        return Response(serialzer.data)
    elif request.method == 'POST':
        serialzer = PlayListSerializer(data=request.data)
        if serialzer.is_valid(raise_exception=True):
            serialzer.save()
            return Response(serialzer.data, status=status.HTTP_201_CREATED)


# 문제 09. PlayList M:N 기능 구현 (5점)
@api_view(['POST'])
def playlist_select_songs(request, playlisy_pk, song_pk):
    pass
