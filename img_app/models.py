from django.db import models

# Create your models here.

class ImageModel(models.Model):
    title = models.CharField(max_length=255)
    desc  = models.TextField()
    img = models.ImageField(upload_to="uche_pictures/")
    date_added = models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
        return self.title
    