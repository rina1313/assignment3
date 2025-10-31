from django.shortcuts import render, get_object_or_404
from .models import Announcement


def home_view(request):
    
    latest_announcement = Announcement.objects.order_by('-pub_date').first()
    context = {'latest_announcement': latest_announcement}
    return render(request, 'announcements/home.html', context)


def announcement_list(request):
    # Get all announcements, ordered by publish date (newest first)
    announcements = Announcement.objects.order_by('-pub_date')
    context = {'announcements': announcements}
    return render(request, 'announcements/list.html', context)


def announcement_detail(request, pk):
    # Retrieve the announcement or return a 404 error
    announcement = get_object_or_404(Announcement, pk=pk)
    context = {'announcement': announcement}
    return render(request, 'announcements/detail.html', context)

