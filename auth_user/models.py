from django.db import models
from django.contrib.auth.models import AbstractUser
from film.models import Film


class User(AbstractUser):
    history = models.ManyToManyField(Film)