from . import views
from django.urls import path


urlpatterns = [
    path('',views.productview,name='home')
    
]