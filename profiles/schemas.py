"""Data structures describing a profile, independent of the API format."""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Self

from .exceptions import InvalidProfile

def _parse_dt(value: str) -> datetime:
    """Parse an ISO 8601 string, accepting the ``Z`` UTC suffix.

    Raises:
        ValueError: If ``value`` is not a valid ISO 8601 datetime.
    """
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def _full_years(start: datetime, end: datetime) -> int:
    """Return the number of complete years between two dates.

    The month and day are compared, so a birthday not yet reached in ``end``'s
    year is not counted.
    """
    return end.year - start.year - ((end.month, end.day) < (start.month, start.day))

@dataclass(frozen=True, slots=True)
class Profile:
    """Immutable, flattened view of a user returned by the Random User API.

    The API nests its data and returns ``picture`` as a dict; this class is the
    only place that knows that format, so templates receive plain attributes.

    Attributes:
        username: Unique login name.
        title: Honorific (``"Ms"``, ``"Mr"``...).
        first_name: Given name.
        last_name: Family name.
        email: Contact email address.
        age: Current age in years.
        age_at_registration: Age in full years when the user registered.
        thumbnail_url: HTTPS URL of the thumbnail picture.
    """
    username: str
    title: str
    first_name: str
    last_name: str
    email: str
    age: int
    age_at_registration: int
    thumbnail_url: str

    @classmethod
    def from_api(cls, raw: Mapping[str, Any]) -> Self:
        """Build a profile from one ``results`` item of the API response.

        Args:
            raw: A single user object as decoded from the API JSON.

        Returns:
            The corresponding :class:`Profile`.

        Raises:
            InvalidProfile: If a field is missing, has a wrong type, or the
                thumbnail URL does not use HTTPS.
        """
        try:
            born = _parse_dt(raw["dob"]["date"])
            joined = _parse_dt(raw["registered"]["date"])
            profile = cls(
                username=str(raw["login"]["username"]),
                title=str(raw["name"]["title"]),
                first_name=str(raw["name"]["first"]),
                last_name=str(raw["name"]["last"]),
                email=str(raw["email"]),
                age=int(raw["dob"]["age"]),
                age_at_registration=_full_years(born, joined),
                thumbnail_url=str(raw["picture"]["thumbnail"]),
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise InvalidProfile(f"Invalid profile data: {exc}") from exc

        if not profile.thumbnail_url.startswith("https://"):
            raise InvalidProfile(f"Invalid thumbnail URL: {profile.thumbnail_url}")

        return profile
