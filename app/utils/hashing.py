import hashlib


def hash_email(content: str) -> str:

    return hashlib.md5(content.strip().lower().encode()).hexdigest()