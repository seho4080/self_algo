from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status

from .serializers import ArtistsListSerializer, ArtistsSerializer, SongSerializer, SongListSerializer
from .models import Artist, Song


# Create your views here.
@api_view(['GET', 'POST'])
def artists_list_create(request):
    if request.method == 'GET':
        artists = Artist.objects.all()
        serializer = ArtistsListSerializer(artists, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = ArtistsSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

# 05. Song 객체 생성 (10점)
@api_view(['POST'])
def song_create(request, artist_pk):
    song_serialzer = SongSerializer(data=request.data)
    if song_serialzer.is_valid(raise_exception=True):
        print(song_serialzer.data)
        song_serialzer.save()
        return Response(song_serialzer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def songs_list(request, song_pk):
    if request.method == 'GET':
        songs = Song.objects.get(pk=song_pk)
        serializer = SongListSerializer(songs)
        print(serializer.data)
        return Response(serializer.data)
