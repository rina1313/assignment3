# announcements/models.py

from django.db import models

class Announcement(models.Model):
    """
    Model to store announcement details.
    """
    title = models.CharField(max_length=200)
    # The 'short_description' will be shown on the list page
    short_description = models.TextField(max_length=300)
    # The 'full_content' will be shown on the detail page and toggled
    full_content = models.TextField()
    pub_date = models.DateTimeField('date published', auto_now_add=True)

    def __str__(self):
        return self.title
    
    # Simple method to check if there is content to 'read more'
    def needs_read_more(self):
        return len(self.full_content) > len(self.short_description)