from django.urls import path
from JobPortal.views import *


urlpatterns = [

path('register/', register_view, name='register_view'),

]