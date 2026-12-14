"""Read-only database queries for the profiles app."""

from django.db.models import QuerySet

from django_app.models import RandomUser

def list_adult_users() -> QuerySet[RandomUser]:
    """Return adult users ordered by last name (A-Z), then first name (Z-A).

    Only the columns needed for display are loaded. The queryset is lazy:
    nothing hits the database until it is iterated or paginated.
    """
    return (
        RandomUser.objects.adults()
        .order_by_username()
        .only("first_name", "last_name", "age", "thumbnail_url")
    )
