from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from .models import Film

# Create your views here.
class Homepage(TemplateView):
    template_name = 'homepage.html'


class Movies_page(ListView):
    template_name = 'movies.html'
    model = Film

class Detail_movie(DetailView):
    template_name = 'detail_movie.html'
    model = Film