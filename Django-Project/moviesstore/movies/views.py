from django.shortcuts import render
from .models import Movie

def index(request):
    search_query = request.GET.get('search', '')
    if search_query:
        movies = Movie.objects.filter(name__icontains=search_query)
    else:
        movies = Movie.objects.all()
    template_data = {'Title': 'Movies Store', 'movies': movies}
    return render(request, 'movies/index.html', 
    {'template_data': template_data})
# Create your views here.
