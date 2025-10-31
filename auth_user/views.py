from django.shortcuts import render
from django.urls import reverse
from django.views.generic import FormView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RegisterForm
from .models import User

# Create your views here.
class Register(FormView):
    template_name = 'register.html'
    form_class = RegisterForm

    def form_valid(self, form):
        form.save()
        
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('film:login')


class Profile_page(LoginRequiredMixin, UpdateView):
    template_name = 'edit_profile.html'
    model = User

    fields = ['first_name', 'last_name', 'email']

    def get_success_url(self):
        return reverse('film:movies_page')