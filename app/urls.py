from django.urls import path
from .views import Home,Contact,About
urlpatterns=[
 path("",Home), # url/route     view
 path("contact/",Contact),
 path("about/",About),
]