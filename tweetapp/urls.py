from django.urls import path
from tweetapp import views


urlpatterns = [
    path('', views.index, name='index')
]