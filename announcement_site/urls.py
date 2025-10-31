
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # The root URL (/) and /announcements/ are handled by the 'announcements' app
    path('', include('announcements.urls')),
]