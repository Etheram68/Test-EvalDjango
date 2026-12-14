from django.db.models import QuerySet

from django_app.models import RandomUser

def list_adult_users() -> QuerySet[RandomUser]:
    """Return a queryset of adult users."""
    return (
        RandomUser.objects.adults()
        .alphabetical()
        .only("first_name", "last_name", "age", "thumbnail_url")
    )
