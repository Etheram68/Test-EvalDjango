from collections.abstract import Mapping
from dataClasses import dataclass
from datetime import datetime
from typing import Any, Self

from .exeptions import InvalidProfile

def _parse_dt(value: str) -> datetime:
    """Parse a datetime string into a datetime object."""
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def _full_years(start: datetime, end: datetime) -> int:
    """Calculate the number of full years between two dates."""
    return end.year - start.year - ((end.month, end.day) < (start.month, start.day))

@dataclass(frozen=True, slots=True)
class Profile:
    """A class representing a user profile."""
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
        """Create a Profile instance from raw API data."""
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
