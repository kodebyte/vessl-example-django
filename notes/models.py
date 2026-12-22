from django.db import models


class Note(models.Model):
    body = models.CharField(max_length=200)
    done_at = models.DateTimeField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
