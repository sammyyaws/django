from django.urls import path
from . import  views
from Rest_api.views import Employee,Employeeinfo
urlpatterns=[
    path("",views.Rest),
    path("<int:pk>/",views.RestSingle),
    path("employees/",Employee.as_view() ),
    path("employees/<int:pk>/",Employeeinfo.as_view())
]