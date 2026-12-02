from datetime import datetime, timedelta

from backend.models import ActivityLog, Movie, MovieView, User, WatchHistory


def overview() -> dict:
    today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    return {
        "users": User.objects.count(),
        "movies": Movie.objects(is_active=True).count(),
        "moviesTotal": Movie.objects.count(),
        # WatchHistory stores one row per user, movie, and episode. Count distinct
        # movie IDs so a series with many watched episodes is counted once.
        "moviesWatched": len(WatchHistory.objects.distinct("movie_id")),
        "viewsToday": MovieView.objects(created_at__gte=today_start).count(),
        "watchSessions": WatchHistory.objects.count(),
    }


def charts(days: int = 14) -> dict:
    days = min(30, max(1, days))
    today = datetime.utcnow().date()
    first_day = today - timedelta(days=days - 1)
    since = datetime.combine(first_day, datetime.min.time())
    pipeline = [
        {"$match": {"created_at": {"$gte": since}}},
        {
            "$group": {
                "_id": {
                    "$dateToString": {"format": "%Y-%m-%d", "date": "$created_at"},
                },
                "count": {"$sum": 1},
            }
        },
        {"$sort": {"_id": 1}},
    ]
    rows = list(MovieView.objects.aggregate(pipeline))
    counts = {r["_id"]: r["count"] for r in rows}
    views_by_day = []
    for offset in range(days):
        day = first_day + timedelta(days=offset)
        day_key = day.isoformat()
        views_by_day.append({"date": day_key, "count": counts.get(day_key, 0)})
    return {
        "viewsByDay": views_by_day,
        "recentLogs": ActivityLog.objects.order_by("-created_at").limit(10).count(),
    }
