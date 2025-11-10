from django.shortcuts import render
from .models import Movie, Performance

# Create your views here.
def home(request):
    movie = Movie.objects.all()
    performance = Performance.objects.all()
    return render(request, 'home.html',{'movie':movie, 'performance': performance})

def movie_detail_view(request,pk):
    movie = Movie.objects.filter(id=pk).first()
    performance = Performance.objects.filter(movie=movie)
    return render(request, 'movie_detail.html',{'movie':movie, 'performance': performance})
 