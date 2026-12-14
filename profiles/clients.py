from typing import Protocol

import requests

from .exceptions import InvalidProfile, ProfileUnavailable
from .schemas import Profile

class ProfileClient(Protocol):
    """Protocol for a profile client."""

    def fetch(self) -> Profile: ...

class RandomUserClient:
    """Client for fetching random user profiles from the Random User API."""

    URL = "https://randomuser.me/api/"
    MAX_BYTES = 100_000

    def __init__(self, session: requests.Session | None = None, timeout: float = 5.0) -> None:
        self._session = session or requests.Session()
        self._timeout = timeout

    def fetch(self) -> Profile:
        """Fetch a random user profile from the Random User API."""
        try:
            response = self._session.get(self.URL, timeout=self._timeout, stream=True)
            response.raise_for_status()
            if len(response.content) > self.MAX_BYTES:
                raise ProfileUnavailable("Response content exceeds maximum allowed size.")
            raw = response.json()["results"][0]

        except requests.RequestException as exc:
            raise ProfileUnavailable(f"Failed to fetch profile: {exc}") from exc
        except (KeyError, IndexError, ValueError) as exc:
            raise InvalidProfile(f"Invalid profile data: {exc}") from exc
        return Profile.from_api(raw)
