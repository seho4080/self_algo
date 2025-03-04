from django.urls import path
from . import views


urlpatterns = [
    path('artists/', views.artists_list_create),
    path('artists/<int:artist_pk>/songs/', views.song_create),
    path('songs/<int:song_pk>/', views.songs_list),
]
