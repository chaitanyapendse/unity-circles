from django.shortcuts import render
from django.http import Http404

ALLOWED_PAGES = [
    'landing',
    'dashboard',
    'signup',
    'communities',
    'mentors',
    'meetings',
    'messages',
    'profile',
    'onboarding',
]

def page(request, page_name):
    if page_name not in ALLOWED_PAGES:
        raise Http404()
    return render(request, f'{page_name}.html')
