from typing import Self

from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models
from django.db.models.functions import Lower

ADULT_AGE = 18

class RandomUserQuerySet(models.QuerySet['RandomUser']):
    def adults(self) -> Self:
        """Filter the queryset to include only adult users."""
        return self.filter(age__gte=ADULT_AGE)

    def order_by_username(self) -> Self:
        """Order the queryset by username in a case-insensitive manner."""
        return self.order_by(Lower("last_name"), Lower("first_name").desc())

class RandomUserManager(UserManager.from_queryset(RandomUserQuerySet)):
    """Custom manager for the RandomUser model."""
    pass

class RandomUser(AbstractUser):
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
