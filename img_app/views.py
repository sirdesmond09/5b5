from django.shortcuts import render
from .models import ImageModel

# Create your views here.


def home(request):
    images = ImageModel.objects.all()
    
    data = {
        "images": images
    }
    
    return render(request, 'index.html', context=data)