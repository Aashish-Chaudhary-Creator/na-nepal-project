from datetime import date
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import (
    SiteContent, Meeting, Event,
    CommitteeMember, LiteratureResource
)
from .forms import ContactMessageForm


def get_site_content():
    """Always returns the single SiteContent record, creating defaults if empty."""
    obj, _ = SiteContent.objects.get_or_create(
        id=1,
        defaults={
            'site_title': 'Narcotics Anonymous Nepal',
            'hero_heading': 'Recovery Is Possible',
            'hero_subheading': 'Support, meetings, and fellowship across Nepal.',
            'about_us': 'Edit this About Us text from the admin dashboard.',
            'vision': 'Edit this Vision statement from the admin dashboard.',
            'mission': 'Edit this Mission statement from the admin dashboard.',
            'recovery_info': 'Edit this Recovery information from the admin dashboard.',
            'helpline_number': '+977-XXXXXXXXXX',
            'contact_email': 'info@example.org',
            'office_address': 'Kathmandu, Nepal',
        }
    )
    return obj


def home(request):
    today = date.today()
    return render(request, 'core/home.html', {
        'site': get_site_content(),
        'upcoming_events': Event.objects.filter(event_date__gte=today).order_by('event_date')[:3],
        'committee': CommitteeMember.objects.filter(is_active=True)[:4],
    })


def meetings(request):
    qs = Meeting.objects.filter(is_active=True)
    city = request.GET.get('city', '').strip()
    day = request.GET.get('day', '').strip()
    if city:
        qs = qs.filter(city__icontains=city)
    if day:
        qs = qs.filter(day_of_week=day)

    cities = Meeting.objects.filter(is_active=True).values_list('city', flat=True).distinct().order_by('city')
    return render(request, 'core/meetings.html', {
        'site': get_site_content(),
        'meetings': qs,
        'cities': cities,
        'selected_city': city,
        'selected_day': day,
        'day_choices': Meeting.DAY_CHOICES,
    })


def events(request):
    today = date.today()
    return render(request, 'core/events.html', {
        'site': get_site_content(),
        'upcoming': Event.objects.filter(event_date__gte=today).order_by('event_date'),
        'past': Event.objects.filter(event_date__lt=today).order_by('-event_date'),
    })


def committee(request):
    return render(request, 'core/committee.html', {
        'site': get_site_content(),
        'members': CommitteeMember.objects.filter(is_active=True),
    })


def literature(request):
    return render(request, 'core/literature.html', {
        'site': get_site_content(),
        'resources': LiteratureResource.objects.all(),
    })


def clean_time(request):
    return render(request, 'core/clean_time.html', {
        'site': get_site_content(),
    })


def contact(request):
    form = ContactMessageForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Your message has been sent confidentially.')
        return redirect('contact')
    return render(request, 'core/contact.html', {
        'site': get_site_content(),
        'form': form,
    })