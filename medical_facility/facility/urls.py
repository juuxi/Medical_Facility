from django.urls import path

from . import views

app_name = 'facility'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('add_appointment', views.add_appointment, name='appointment'),
] 