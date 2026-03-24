from django.db import models

class Keywords(models.Model):
    name=models.CharField(max_length=250)
