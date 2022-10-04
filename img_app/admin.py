from django.contrib import admin
from .models import ImageModel


@admin.register(ImageModel)
class ImageModelAdmin(admin.ModelAdmin):
    list_display = ['title', 'desc', 'img', "date_added"]
    list_filter = ["date_added"]