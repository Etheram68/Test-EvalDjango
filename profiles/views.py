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
    """Check if the request is throttled based on the refresh limit and window."""
    key = f"refresh:{request.META.get('REMOTE_ADDR', 'unknown')}"
    cache.add(key, 0, REFRESH_WINDOW)
    try:
        return cache.incr(key) > REFRESH_LIMIT
    except ValueError:
        return False


@require_GET
def index(request: HttpRequest) -> HttpResponse:
    """Render the index page with a list of adult users."""
    try:
        profile, status = fetch_profile(), 200
    except ProfileError:
        profile, status = None, 503
    return render(request, "profiles/index.html", {"profile": profile}, status=status)

@require_POST
def refresh_profile(request: HttpRequest) -> JsonResponse:
    """Fetch and save a new profile, returning the result as JSON."""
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
    """Return a paginated list of adult users as JSON."""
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
