import hashlib


def hash_email(content: str) -> str:
    """
    Convert email content into a unique hash.

    WHY:
    - Fast lookup key
    - Consistent for same input
    """
    return hashlib.md5(content.strip().lower().encode()).hexdigest()