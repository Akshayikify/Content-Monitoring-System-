from django.db import models

class ContentItem(models.Model):
    title=models.CharField(max_length=250)
    source=models.CharField(max_length=250)
    body=models.TextField()
    last_updated=models.DateTimeField()
