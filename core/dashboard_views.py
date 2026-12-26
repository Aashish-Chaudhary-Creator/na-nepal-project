from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import (
    SiteContent, Meeting, Event,
    CommitteeMember, LiteratureResource, ContactMessage
)
from .forms import (
    SiteContentForm, MeetingForm, EventForm,
    CommitteeMemberForm, LiteratureResourceForm
)


def dashboard_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password'),
        )
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard_home')
        messages.error(request, 'Invalid staff username or password.')
    return render(request, 'dashboard/login.html')


def dashboard_logout(request):
    logout(request)
    return redirect('dashboard_login')


@login_required(login_url='dashboard_login')
def dashboard_home(request):
    return render(request, 'dashboard/home.html', {
        'meeting_count': Meeting.objects.count(),
        'event_count': Event.objects.count(),
        'committee_count': CommitteeMember.objects.count(),
        'literature_count': LiteratureResource.objects.count(),
        'message_count': ContactMessage.objects.count(),
        'recent_messages': ContactMessage.objects.order_by('-submitted_at')[:5],
    })


@login_required(login_url='dashboard_login')
def edit_site_content(request):
    site, _ = SiteContent.objects.get_or_create(id=1)
    form = SiteContentForm(request.POST or None, instance=site)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Site content updated.')
        return redirect('dashboard_site_content')
    return render(request, 'dashboard/form.html', {
        'title': 'Edit Site Content',
        'form': form,
        'back_url': 'dashboard_home',
    })


# ---------- Meetings CRUD ----------
@login_required(login_url='dashboard_login')
def manage_meetings(request):
    return render(request, 'dashboard/meetings_list.html', {
        'meetings': Meeting.objects.all(),
    })


@login_required(login_url='dashboard_login')
def meeting_form(request, pk=None):
    obj = get_object_or_404(Meeting, pk=pk) if pk else None
    form = MeetingForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Meeting saved.')
        return redirect('dashboard_meetings')
    return render(request, 'dashboard/form.html', {
        'title': 'Edit Meeting' if obj else 'Add Meeting',
        'form': form,
        'back_url': 'dashboard_meetings',
    })


@login_required(login_url='dashboard_login')
def delete_meeting(request, pk):
    obj = get_object_or_404(Meeting, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Meeting deleted.')
    return redirect('dashboard_meetings')


# ---------- Events CRUD ----------
@login_required(login_url='dashboard_login')
def manage_events(request):
    return render(request, 'dashboard/events_list.html', {
        'events': Event.objects.all().order_by('-event_date'),
    })


@login_required(login_url='dashboard_login')
def event_form(request, pk=None):
    obj = get_object_or_404(Event, pk=pk) if pk else None
    form = EventForm(request.POST or None, request.FILES or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Event saved.')
        return redirect('dashboard_events')
    return render(request, 'dashboard/form.html', {
        'title': 'Edit Event' if obj else 'Add Event',
        'form': form,
        'back_url': 'dashboard_events',
    })


@login_required(login_url='dashboard_login')
def delete_event(request, pk):
    obj = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Event deleted.')
    return redirect('dashboard_events')


# ---------- Committee CRUD ----------
@login_required(login_url='dashboard_login')
def manage_committee(request):
    return render(request, 'dashboard/committee_list.html', {
        'members': CommitteeMember.objects.all(),
    })


@login_required(login_url='dashboard_login')
def committee_form(request, pk=None):
    obj = get_object_or_404(CommitteeMember, pk=pk) if pk else None
    form = CommitteeMemberForm(request.POST or None, request.FILES or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Committee member saved.')
        return redirect('dashboard_committee')
    return render(request, 'dashboard/form.html', {
        'title': 'Edit Committee Member' if obj else 'Add Committee Member',
        'form': form,
        'back_url': 'dashboard_committee',
    })


@login_required(login_url='dashboard_login')
def delete_committee(request, pk):
    obj = get_object_or_404(CommitteeMember, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Committee member deleted.')
    return redirect('dashboard_committee')


# ---------- Literature CRUD ----------
@login_required(login_url='dashboard_login')
def manage_literature(request):
    return render(request, 'dashboard/literature_list.html', {
        'resources': LiteratureResource.objects.all(),
    })


@login_required(login_url='dashboard_login')
def literature_form(request, pk=None):
    obj = get_object_or_404(LiteratureResource, pk=pk) if pk else None
    form = LiteratureResourceForm(request.POST or None, request.FILES or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Resource saved.')
        return redirect('dashboard_literature')
    return render(request, 'dashboard/form.html', {
        'title': 'Edit Resource' if obj else 'Add Resource',
        'form': form,
        'back_url': 'dashboard_literature',
    })


@login_required(login_url='dashboard_login')
def delete_literature(request, pk):
    obj = get_object_or_404(LiteratureResource, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Resource deleted.')
    return redirect('dashboard_literature')