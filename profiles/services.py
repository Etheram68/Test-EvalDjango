from django.db import transaction

from django_app.models import RandomUser

from .clients import ProfileClient, RandomUserClient
from .schemas import Profile

def fetch_profile(client: ProfileClient | None = None) -> Profile:
    """Fetch a profile from the external API."""
    return (client or RandomUserClient()).fetch()


@transaction.atomic
def save_profile(profile: Profile) -> RandomUser:
    """Save a profile to the database."""
    user, created = RandomUser.objects.update_or_create(
        username=profile.username,
        defaults={
            "first_name": profile.first_name,
            "last_name": profile.last_name,
            "email": profile.email,
            "age": profile.age,
            "thumbnail_url": profile.thumbnail_url,
        },
    )
    if created:
        user.set_unusable_password()
        user.save(update_fields=["password"])
    return user
