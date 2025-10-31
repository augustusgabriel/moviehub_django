from django.urls import path
from django.contrib.auth import views as auth_view
from .views import Homepage, Movies_page, Detail_movie, Search_movie
from auth_user.views import Register, Profile_page

app_name = 'film'

urlpatterns = [
    path('', Homepage.as_view(), name='homepage'),
    path('movies/', Movies_page.as_view(), name='movies_page'),
    path('movies/<int:pk>', Detail_movie.as_view(), name='detail_movie'),
    path('movies/search/', Search_movie.as_view(), name='search_movie'),
    path('login/', auth_view.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_view.LogoutView.as_view(template_name='logout.html'), name='logout'),
    path('register/', Register.as_view(), name='register'),
    path('profile/edit/', Profile_page.as_view(), name='edit_profile'),
]