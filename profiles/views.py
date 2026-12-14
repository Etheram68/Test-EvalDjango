from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET

from .clients import RandomUserClient
from .exceptions import ProfileError

@require_GET
def index(request: HttpRequest) -> HttpResponse:
    """View to fetch and display a random user profile."""
    try:
        profile = RandomUserClient().fetch()
        status = 200
    except ProfileError:
        profile, status = None, 503
    return render(request, "profiles/index.html", {"profile": profile}, status=status)
