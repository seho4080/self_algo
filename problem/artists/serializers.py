from rest_framework import serializers
from .models import Artist, Song


# 문제 04. Artist 전체 목록 조회 (10점)
class ArtistsListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Artist
        fields = ('id','name',)

class ArtistsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Artist
        fields = '__all__'

# 05. Song 객체 생성 (10점)
class SongSerializer(serializers.ModelSerializer):
    # artist = ArtistsListSerializer(read_only=True)
    class Meta:
        model = Song
        # fields= "__all__"
        read_only_fields = (
            "artist",
            "featuring",
        )
        # exclude =('artist','featuring',)


# 문제 06. Song 객체 상세 조회 (10점)
class SongListSerializer(serializers.ModelSerializer):
    artist = ArtistsListSerializer(read_only=True)
    class Meta:
        model = Song
        fields = '__all__'
