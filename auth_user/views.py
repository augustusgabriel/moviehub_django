from django.shortcuts import render
from django.urls import reverse
from django.views.generic import FormView, UpdateView, TemplateView
from .forms import RegisterForm

# Create your views here.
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