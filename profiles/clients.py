"""HTTP clients used to obtain profiles from external services."""


from typing import Protocol

import requests

from .exceptions import InvalidProfile, ProfileUnavailable
from .schemas import Profile

class ProfileClient(Protocol):
    """Interface of anything able to provide a :class:`Profile`.

    Services depend on this protocol, so tests can inject a fake client.
    """

    def fetch(self) -> Profile:
        """Return one profile.

        Raises:
            ProfileUnavailable: If the source cannot be reached.
            InvalidProfile: If the source returns unusable data.
        """
        ...

class RandomUserClient:
    """HTTP client for the Random User API (https://randomuser.me).

    Args:
        session: Optional ``requests.Session`` to reuse connections or to mock.
        timeout: Seconds to wait for the API before giving up.
    """

    URL = "https://randomuser.me/api/"
    MAX_BYTES = 100_000

    def __init__(self, session: requests.Session | None = None, timeout: float = 5.0) -> None:
        self._session = session or requests.Session()
        self._timeout = timeout

    def fetch(self) -> Profile:
        """Fetch one random profile from the API.

        Returns:
            The profile built from the first result.

        Raises:
            ProfileUnavailable: On network error, timeout, HTTP error status
                or response larger than ``MAX_BYTES``.
            InvalidProfile: If the JSON is malformed or fields are missing.
        """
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
