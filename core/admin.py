from django.contrib import admin
from .models import (
    SiteContent, Meeting, Event,
    CommitteeMember, LiteratureResource, ContactMessage
)

admin.site.register(SiteContent)
admin.site.register(Meeting)
admin.site.register(Event)
admin.site.register(CommitteeMember)
admin.site.register(LiteratureResource)
admin.site.register(ContactMessage)