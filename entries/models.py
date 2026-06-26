from django.db import models
from django.utils import timezone

# Create your models here.
class Entry(models.Model):
    user = models.CharField(max_length=255)
    date = models.DateField(default=timezone.localdate)
    text = models.TextField(blank=False, error_messages={"required": "Please enter a text."})
    created = models.DateTimeField(blank=True, null=True, default=timezone.now)

    def __str__(self):
        return self.name