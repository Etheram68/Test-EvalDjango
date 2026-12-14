"""User model and query helpers for the ``django_app`` application."""

from typing import Self

from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.db.models.functions import Lower

ADULT_AGE = 18

class RandomUserQuerySet(models.QuerySet['RandomUser']):
    """Chainable query helpers for :class:`RandomUser`."""

    def adults(self) -> Self:
        """Keep only users aged ``ADULT_AGE`` or more.

        Users whose age is unknown (``NULL``) are excluded.
        """
        return self.filter(age__gte=ADULT_AGE)

    def order_by_username(self) -> Self:
        """Order by last name (A-Z), then first name (Z-A).

        Both comparisons are case-insensitive, so ``"abel"`` sorts before
        ``"Martin"``. Despite its name, the method does not use ``username``.
        """
        return self.order_by(Lower("last_name"), Lower("first_name").desc())

class RandomUserManager(UserManager.from_queryset(RandomUserQuerySet)):
    """Manager exposing :class:`RandomUserQuerySet` helpers.

    It is a named class (not the one built by ``from_queryset()`` alone)
    because ``UserManager`` is serialized into migrations.
    """

class RandomUser(AbstractUser):
    """Project user model, enriched with data from the Random User API.

    Attributes:
        age: Current age in years, or ``None`` if unknown.
        thumbnail_url: HTTPS URL of the profile picture thumbnail.
    """
    age = models.PositiveSmallIntegerField(null=True, blank=True, db_index=True)
    thumbnail_url = models.URLField(max_length=500, blank=True)

    objects = RandomUserManager()

    class Meta(AbstractUser.Meta):
        constraints = [
            models.CheckConstraint(
                condition=models.Q(age__isnull=True) | models.Q(age__range=(0, 150)),
                name="randomuser_age_range",
            ),
        ]
