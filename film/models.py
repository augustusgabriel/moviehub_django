from django.db import models
from django.utils import timezone

GENRES = (
    ('ACTION', 'Action'),
    ('ADVENTURE', 'Adventure'),
    ('ANIMATION', "Animation"),
    ('COMEDY', 'Comedy'),
    ('DRAMA', 'Drama'),
    ('HORROR', 'Horror'),
    ('ROMANCE', 'Romance'),
    ('THRILLER', 'Thriller'),
    ('CRIME', 'Crime'),
    ('SCI-FI', 'Sci-Fi'),
    ('FAMILY', 'Family'),
    ('FANTASY', 'Fantasy'),
)


# Film Model
class Film(models.Model):
    title = models.CharField(max_length=70)
    description = models.TextField(max_length=2000)
    genre = models.CharField(max_length=20, choices=GENRES)
    thumb = models.ImageField(upload_to='thumbnails')
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

# Episodes Model
class Episode(models.Model):
    film = models.ForeignKey("Film", related_name="episodes", on_delete=models.CASCADE)
    title = models.CharField(max_length=70)
    video = models.URLField()

    def __str__(self):
        return self.title