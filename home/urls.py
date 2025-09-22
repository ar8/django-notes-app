from django.urls import path
from . import views

app_name = 'home'  # Add this line

urlpatterns = [
    # http://127.0.0.1:8000/home/
    # function based views
    # path('home/', views.home),
    # path('authorized/', views.authorized),
    # class based views
    path('', views.HomePageView.as_view(), name='home'),
    path('authorized/', views.AuthorizedView.as_view(), name='authorized'),

]