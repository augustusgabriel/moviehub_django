from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.generic import TemplateView, ListView, DetailView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Film
from auth_user.models import User
from auth_user.forms import RegisterForm, HomePageForm

# Create your views here.
class Homepage(FormView):
    template_name = 'homepage.html'
    form_class = HomePageForm

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('film:movies_page')
        else:
            return super().get(request, *args, **kwargs)
    
    def get_success_url(self):
        email = self.request.POST.get('email')
        
        user = User.objects.filter(email=email)

        if user:
            return reverse('film:login')
        else:
            return reverse('film:register')


class Movies_page(LoginRequiredMixin, ListView):
    template_name = 'movies.html'
    model = Film

class Detail_movie(LoginRequiredMixin, DetailView):
    template_name = 'detail_movie.html'
    model = Film

    def get(self, request, *args, **kwargs):
        film = self.get_object()

        film.views += 1
        film.save()

        user = request.user
        user.history.add(film)
        
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super(Detail_movie, self).get_context_data(**kwargs)

        film = self.get_object()

        related_films = self.model.objects.filter(genre=film.genre).exclude(pk=film.pk).order_by('?')[:5]

        context['related_films'] = related_films

        return context

class Search_movie(LoginRequiredMixin, ListView):
    template_name = 'search.html'

    model = Film

    def get_queryset(self):
        query = self.request.GET.get('query')

        if (query):
            object_list = self.model.objects.filter(title__icontains=query)
            return object_list 
        else:
            return None

class Register(FormView):
    template_name = 'register.html'
    form_class = RegisterForm

    def form_valid(self, form):
        form.save()
        
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('film:login')


class Profile_page(TemplateView):
    template_name = ''