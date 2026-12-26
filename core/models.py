from django.db import models
from cloudinary_storage.storage import RawMediaCloudinaryStorage

class LiteratureResource(models.Model):
    ...
    file = models.FileField(
        upload_to='literature/',
        storage=RawMediaCloudinaryStorage(),
        blank=True,
        null=True,
    )

class SiteContent(models.Model):
    """Stores homepage text, About Us, Vision, Mission, Recovery & Helpline info."""
    site_title = models.CharField(max_length=150, default="Narcotics Anonymous Nepal")
    hero_heading = models.CharField(max_length=200)
    hero_subheading = models.TextField()
    about_us = models.TextField()
    vision = models.TextField()
    mission = models.TextField()
    recovery_info = models.TextField()
    helpline_number = models.CharField(max_length=50)
    contact_email = models.EmailField()
    office_address = models.CharField(max_length=255)
    hero_image = models.ImageField(upload_to='site/', blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Site Content"

    def __str__(self):
        return self.site_title


class Meeting(models.Model):
    FORMAT_CHOICES = [
        ('Open', 'Open'),
        ('Closed', 'Closed'),
        ('Online', 'Online'),
    ]
    group_name = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    area_or_location = models.CharField(max_length=255)
    meeting_date = models.DateField(null=True, blank=True, help_text="Optional: specific date for a one-time or special meeting")
    start_time = models.TimeField()
    end_time = models.TimeField(blank=True, null=True)
    meeting_format = models.CharField(max_length=10, choices=FORMAT_CHOICES, default='Open')
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['city', 'start_time']

    def __str__(self):
        if self.meeting_date:
            return f"{self.group_name} ({self.city} - {self.meeting_date})"
        return f"{self.group_name} ({self.city})"


class Event(models.Model):
    title = models.CharField(max_length=200)
    event_date = models.DateField()
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    location = models.CharField(max_length=255)
    description = models.TextField()
    banner = models.ImageField(upload_to='events/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-event_date']

    def __str__(self):
        return self.title


class CommitteeMember(models.Model):
    full_name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='committee/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'full_name']

    def __str__(self):
        return f"{self.full_name} — {self.role}"


class LiteratureResource(models.Model):
    CATEGORY_CHOICES = [
        ('Pamphlet', 'Information Pamphlet'),
        ('Book', 'Book / Guide'),
        ('Form', 'Service Form'),
        ('Other', 'Other Resource'),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Pamphlet')
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='literature/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100, blank=True, help_text="Optional for anonymity")
    email_or_phone = models.CharField(max_length=120, blank=True)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.subject} ({self.submitted_at.date()})"