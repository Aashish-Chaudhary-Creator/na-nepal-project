from django.urls import path
from . import views, dashboard_views

urlpatterns = [
    # ---------- Public Pages ----------
    path('', views.home, name='home'),
    path('meetings/', views.meetings, name='meetings'),
    path('events/', views.events, name='events'),
    path('committee/', views.committee, name='committee'),
    path('literature/', views.literature, name='literature'),
    path('clean-time/', views.clean_time, name='clean_time'),
    path('contact/', views.contact, name='contact'),

    # ---------- Custom Admin Dashboard ----------
    path('dashboard/login/', dashboard_views.dashboard_login, name='dashboard_login'),
    path('dashboard/logout/', dashboard_views.dashboard_logout, name='dashboard_logout'),
    path('dashboard/', dashboard_views.dashboard_home, name='dashboard_home'),
    path('dashboard/site-content/', dashboard_views.edit_site_content, name='dashboard_site_content'),

    # Meetings CRUD
    path('dashboard/meetings/', dashboard_views.manage_meetings, name='dashboard_meetings'),
    path('dashboard/meetings/add/', dashboard_views.meeting_form, name='dashboard_meeting_add'),
    path('dashboard/meetings/<int:pk>/edit/', dashboard_views.meeting_form, name='dashboard_meeting_edit'),
    path('dashboard/meetings/<int:pk>/delete/', dashboard_views.delete_meeting, name='dashboard_meeting_delete'),

    # Events CRUD
    path('dashboard/events/', dashboard_views.manage_events, name='dashboard_events'),
    path('dashboard/events/add/', dashboard_views.event_form, name='dashboard_event_add'),
    path('dashboard/events/<int:pk>/edit/', dashboard_views.event_form, name='dashboard_event_edit'),
    path('dashboard/events/<int:pk>/delete/', dashboard_views.delete_event, name='dashboard_event_delete'),

    # Committee CRUD
    path('dashboard/committee/', dashboard_views.manage_committee, name='dashboard_committee'),
    path('dashboard/committee/add/', dashboard_views.committee_form, name='dashboard_committee_add'),
    path('dashboard/committee/<int:pk>/edit/', dashboard_views.committee_form, name='dashboard_committee_edit'),
    path('dashboard/committee/<int:pk>/delete/', dashboard_views.delete_committee, name='dashboard_committee_delete'),

    # Literature CRUD
    path('dashboard/literature/', dashboard_views.manage_literature, name='dashboard_literature'),
    path('dashboard/literature/add/', dashboard_views.literature_form, name='dashboard_literature_add'),
    path('dashboard/literature/<int:pk>/edit/', dashboard_views.literature_form, name='dashboard_literature_edit'),
    path('dashboard/literature/<int:pk>/delete/', dashboard_views.delete_literature, name='dashboard_literature_delete'),
]
