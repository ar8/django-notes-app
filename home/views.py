# from django.shortcuts import render
# from django.http import HttpResponse
# from datetime import datetime
# from django.contrib.auth.decorators import login_required


# Create your views here. function based views
# def home(request):
#     current_time = datetime.now()
#     return render(request, 'home/welcome.html', {'current_time': current_time})
#     # return HttpResponse("Welcome to the Home Page!")  # Simple text response  

# @login_required(login_url='/admin/login/')
# def authorized(request):
#     return render(request, 'home/authorized.html', {})

# class based views
from django.shortcuts import render
from datetime import datetime
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
# logout
from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect
# singup
from django.views.generic import CreateView
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm


class LoginPageView(LoginView):
    template_name = 'home/login.html'
    redirect_authenticated_user = True


def logout_view(request):
    """Custom logout that redirects to login page"""
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.info(request, f'{username}, you have been logged out. Please log in again.')

    return redirect('/login/')


class SignupPageView(CreateView):
    model = User
    template_name = 'home/signup.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')


class HomePageView(TemplateView):
    template_name = 'home/welcome.html'
    model = None  # No model associated

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_time'] = datetime.now()
        return context


class AuthorizedView(LoginRequiredMixin, TemplateView):
    template_name = 'home/authorized.html'
    login_url = '/admin/login/'
