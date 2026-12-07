
from src.security_example import hash_password


def test_hash_password():
    salt, password_hash = hash_password("test123")

    assert len(salt) == 16
    assert len(password_hash) == 32


def test_hash_password_uses_random_salt():
    salt1, hash1 = hash_password("test123")
    salt2, hash2 = hash_password("test123")

    assert salt1 != salt2
    assert hash1 != hash2
