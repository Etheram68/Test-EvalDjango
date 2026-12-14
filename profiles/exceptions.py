"""Exceptions raised while retrieving or validating profiles."""

class ProfileError(Exception):
    """Base class for all profile-related errors."""
    pass

class ProfileUnavailable(ProfileError):
    """Raised when the external service cannot provide a profile.

    Typical causes: network failure, timeout, HTTP error or oversized response.
    """
    pass

class InvalidProfile(ProfileError):
    """Raised when the service answered with data that is missing or unsafe."""
    pass
