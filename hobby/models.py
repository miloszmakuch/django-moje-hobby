from django.db import models

class Game(models.Model):
    title = models.CharField(max_length=120)
    genre = models.CharField(max_length=60)
    platform = models.CharField(max_length=60)
    release_year = models.IntegerField()
    description = models.TextField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.release_year})"
