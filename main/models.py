from django.contrib.auth.models import User
from django.db import models
from django.conf import settings

class Subscriber(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    wishes = models.CharField(max_length=255, blank=True)


    def __str__(self):
        return self.name

class Game(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    platform = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Play_list(models.Model):
    name = models.CharField(max_length=150)
    platform = models.CharField(max_length=50)
    duration = models.DurationField()
    artist = models.CharField(max_length=100)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Track(models.Model):
    title = models.CharField(max_length=100)
    artist = models.CharField(max_length=100)
    platform = models.CharField(max_length=100)
    duration = models.DurationField()
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tracks'
    )


    def __str__(self):
        return f"{self.title} - {self.artist}"




class News(models.Model):
    title = models.CharField(max_length=250)
    content = models.TextField()
    autor = models.ForeignKey(User, on_delete= models.CASCADE)
    data_create = models.DateTimeField(auto_now_add=True)
    data_update = models.DateTimeField(auto_now=True)
    STATUS_CHOISES = [
        ("draft",'Черновик'),
        ("published", 'Опубликовано')
    ]

    status = models.CharField(max_length=10, choices=STATUS_CHOISES, default='draft')

    def __str__(self):
        return self.title

class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete= models.CASCADE)

    def __str__(self):
        return self.title
