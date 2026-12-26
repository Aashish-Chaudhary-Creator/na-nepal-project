from django import forms
from .models import (
    ContactMessage, SiteContent, Meeting, Event,
    CommitteeMember, LiteratureResource
)


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email_or_phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Optional (leave blank to stay anonymous)'
            }),
            'email_or_phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Optional email or phone for a reply'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'How can we help?'
            }),
        }


class SiteContentForm(forms.ModelForm):
    class Meta:
        model = SiteContent
        fields = [
            'site_title', 'hero_heading', 'hero_subheading',
            'about_us', 'vision', 'mission', 'recovery_info',
            'helpline_number', 'contact_email', 'office_address',
        ]
        widgets = {
            field: forms.Textarea(attrs={'class': 'form-control', 'rows': 4})
            if field in ('about_us', 'vision', 'mission', 'recovery_info', 'hero_subheading')
            else forms.TextInput(attrs={'class': 'form-control'})
            for field in fields
        }


class MeetingForm(forms.ModelForm):
    class Meta:
        model = Meeting
        fields = [
            'group_name', 'city', 'area_or_location','meeting_date', 'start_time', 'end_time',
            'meeting_format', 'is_active',
        ]
        widgets = {
            'group_name': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'area_or_location': forms.TextInput(attrs={'class': 'form-control'}),
            'meeting_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'meeting_format': forms.TextInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'event_date', 'start_time', 'end_time', 'location', 'description', 'banner']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'event_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'start_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'end_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'banner': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class CommitteeMemberForm(forms.ModelForm):
    class Meta:
        model = CommitteeMember
        fields = ['full_name', 'role', 'bio', 'photo', 'display_order', 'is_active']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'display_order': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class LiteratureResourceForm(forms.ModelForm):
    class Meta:
        model = LiteratureResource
        fields = ['title', 'category', 'description', 'file']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'file': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }