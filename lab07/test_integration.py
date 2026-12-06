import pytest

from auth import AuthService
from profile import ProfileService


@pytest.fixture
def services():
    auth = AuthService()
    return auth, ProfileService(auth)


# Bottom-up step 1: test the lower module (AuthService) on its own
def test_auth_login_success():
    auth = AuthService()
    token = auth.login("ada", "pass123")
    assert token == "token-ada"
    assert auth.get_username(token) == "ada"


def test_auth_login_wrong_password():
    auth = AuthService()
    assert auth.login("ada", "wrong") is None


# Bottom-up step 2: test both modules working together
def test_login_then_get_profile(services):
    auth, profiles = services
    token = auth.login("ada", "pass123")
    assert profiles.get_profile(token)["name"] == "Ada Obi"


def test_different_user_gets_own_profile(services):
    auth, profiles = services
    token = auth.login("bola", "secret456")
    assert profiles.get_profile(token)["email"] == "bola@example.com"


def test_invalid_token_returns_no_profile(services):
    _, profiles = services
    assert profiles.get_profile("fake-token") is None


def test_failed_login_gives_no_profile(services):
    auth, profiles = services
    token = auth.login("ada", "wrong")
    assert profiles.get_profile(token) is None