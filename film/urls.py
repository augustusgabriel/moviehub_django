from django.urls import path
from .views import Homepage, Movies_page, Detail_movie, Search_movie

app_name = 'film'

urlpatterns = [
    path('', Homepage.as_view(), name='homepage'),
    path('movies/', Movies_page.as_view(), name='movies_page'),
    path('movies/<int:pk>', Detail_movie.as_view(), name='detail_movie'),
    path('movies/search/', Search_movie.as_view(), name='search_movie'),
]