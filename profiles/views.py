"""Views of the ``profiles`` application."""

from django.core.cache import cache
from django.core.paginator import Paginator
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from .exceptions import ProfileError
from .selectors import list_adult_users
from .services import fetch_profile, save_profile

REFRESH_LIMIT = 10  # requests
REFRESH_WINDOW = 60  # seconds

def _is_throttled(request: HttpRequest) -> bool:
    """Return ``True`` if the client IP exceeded ``REFRESH_LIMIT`` per window.

    Uses the cache as a counter keyed by ``REMOTE_ADDR``. Behind a proxy that
    address is the proxy's, so configure it properly in production.
    """
    key = f"refresh:{request.META.get('REMOTE_ADDR', 'unknown')}"
    cache.add(key, 0, REFRESH_WINDOW)
    try:
        return cache.incr(key) > REFRESH_LIMIT
    except ValueError:
        return False


@require_GET
def index(request: HttpRequest) -> HttpResponse:
    """Render the home page with one freshly fetched profile.

    Read-only: nothing is written to the database. Responds with ``503`` and
    an empty profile if the external API is unavailable.
    """
    try:
        profile, status = fetch_profile(), 200
    except ProfileError:
        profile, status = None, 503
    return render(request, "profiles/index.html", {"profile": profile}, status=status)

@require_POST
def refresh_profile(request: HttpRequest) -> HttpResponse:
    """Fetch, save and render a new profile as an HTML fragment.

    Called by the page's JavaScript. Responds with ``429`` when throttled and
    ``503`` if the external API is unavailable. CSRF-protected.
    """
    if _is_throttled(request):
        return HttpResponse("Trop de requêtes.", status=429)
    try:
        profile = fetch_profile()
        save_profile(profile)
        status = 200
    except ProfileError:
        profile, status = None, 503
    return render(request, "profiles/_card.html", {"profile": profile}, status=status)


@require_GET
def adult_users(request: HttpRequest) -> JsonResponse:
    """Return adult users as JSON, 20 per page.

    Query parameters:
        page: 1-based page number (invalid values fall back to a valid page).

    Returns:
        ``{"count", "page", "num_pages", "results"}``, where each result has
        ``first_name``, ``last_name``, ``age`` and ``thumbnail_url``.
    """
    paginator = Paginator(list_adult_users(), 20)
    page = paginator.get_page(request.GET.get("page"))
    results = [
        {
            "first_name": u.first_name,
            "last_name": u.last_name,
            "age": u.age,
            "thumbnail_url": u.thumbnail_url,
        }
        for u in page
    ]
    return JsonResponse(
        {
            "count": paginator.count,
            "page": page.number,
            "num_pages": paginator.num_pages,
            "results": results,
        }
    )
