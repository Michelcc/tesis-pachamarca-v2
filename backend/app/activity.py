"""Presencia reciente por usuario (memoria; reinicia con el proceso)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

USER_LAST_SEEN: dict[str, datetime] = {}


def touch_user(username: str) -> None:
    USER_LAST_SEEN[username.strip().lower()] = datetime.now(timezone.utc)


def active_within_minutes(minutes: int = 15) -> tuple[int, list[str]]:
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(minutes=minutes)
    active_users = [u for u, t in USER_LAST_SEEN.items() if t >= cutoff]
    return len(active_users), sorted(active_users)
