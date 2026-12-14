class ProfileError(Exception):
    """Base class for profile-related exceptions."""
    pass

class ProfileUnavailable(ProfileError):
    """Raised when a profile is unavailable."""
    pass

class InvalidProfile(ProfileError):
    """Raised when a profile is invalid."""
    pass
