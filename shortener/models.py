from django.db import models

# Create your models here.
class shortURL(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=15, unique=True)
    

  