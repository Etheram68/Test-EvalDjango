"""Business operations of the profiles app (fetching and saving)."""

from django.db import transaction

from django_app.models import RandomUser

from .clients import ProfileClient, RandomUserClient
from .schemas import Profile

def fetch_profile(client: ProfileClient | None = None) -> Profile:
    """Retrieve one profile from an external source.

    Args:
        client: Source to query. Defaults to :class:`RandomUserClient`.

    Raises:
        ProfileError: Propagated from the client on failure.
    """
    return (client or RandomUserClient()).fetch()


@transaction.atomic
def save_profile(profile: Profile) -> RandomUser:
    """Create or update the user matching ``profile.username``.

    New users get an unusable password, so they cannot log in.

    Args:
        profile: The profile to persist.

    Returns:
        The saved :class:`RandomUser`.
    """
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
