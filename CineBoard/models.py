from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):

    title = models.CharField(max_length=255)
    director = models.CharField(max_length=255)
    duration = models.IntegerField()
    country = models.CharField(max_length=255)
    description = models.TextField()
    rating = models.FloatField()
    year = models.IntegerField()
    release_year = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    picture = models.ImageField(upload_to='movies/')

    genres = models.ManyToManyField('Genre', related_name='movies')

    def __str__(self):
        return self.title
    
class Genre(models.Model):

    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Comment(models.Model):

    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.user.username} on {self.movie.title}'
    
class ViPSeats(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE, related_name='vip_seats')
    seat_number = models.CharField(max_length=10)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f'VIP Seat {self.seat_number} for {self.movie.title}'
