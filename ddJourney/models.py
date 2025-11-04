from django.db import models

# Create your models here.
class LearningJourney(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_started = models.DateField()
    date_completed = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title