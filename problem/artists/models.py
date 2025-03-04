from django.db import models

# Create your models here.
class Artist(models.Model):
    name = models.CharField(max_length=30)
    is_group = models.BooleanField(default=False)
    debut = models.DateField()

class Song(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    featuring = models.ManyToManyField(Artist, related_name='feat_songs', default=[ ])
    title = models.TextField()
    duration = models.IntegerField()
    