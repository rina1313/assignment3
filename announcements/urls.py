# announcements/urls.py

from django.urls import path
from . import views

# Set the namespace for the app for better organization
app_name = 'announcements'

urlpatterns = [
    
    # / (Home)
    path('', views.home_view, name='home'), 

    # /announcements/ (List)
    path('announcements/', views.announcement_list, name='list'),

    # /announcements/<id>/ (Detail)
    path('announcements/<int:pk>/', views.announcement_detail, name='detail'), 
]