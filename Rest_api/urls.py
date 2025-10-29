from django.urls import path
from . import  views
from Rest_api.views import Employee
urlpatterns=[
    path("",views.Rest),
    path("<int:pk>/",views.RestSingle),
    path("/employees/",Employee.as_view() ) 
]