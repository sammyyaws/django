from django.urls import path
from . import  views
urlpatterns=[
    path("",views.Rest),
    path("<int:pk>/",views.RestSingle)
]