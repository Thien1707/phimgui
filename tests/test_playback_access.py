from types import SimpleNamespace

from backend.services.playback_access import playback_access


def test_signed_in_users_can_watch():
    user = SimpleNamespace(is_admin=False)
    assert playback_access(user) == {"canWatch": True, "reason": "normal"}


def test_guests_still_need_to_sign_in_to_watch():
    assert playback_access(None) == {"canWatch": False, "reason": "guest"}
