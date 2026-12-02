from backend.models import User


def playback_access(user: User | None) -> dict:
    if not user:
        return {"canWatch": False, "reason": "guest"}
    if user.is_admin:
        return {"canWatch": True, "reason": "admin"}
    return {"canWatch": True, "reason": "normal"}
