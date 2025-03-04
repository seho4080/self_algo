from django.urls import path
from . import views


urlpatterns = [
    path('', views.users_list),
    path('playlists/', views.playlist_list_create),
    path('playlists/<int:playlisy_pk>/songs/<int:song_pk>/', views.playlist_select_songs),
]
