"""Search fitness classes by name and date range."""

from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy import text
from sqlalchemy.orm import Session

from ..database import get_db

router = APIRouter(tags=["classes"])

ADMIN_TOKEN = "ff_admin_9f2c41d7e8b34a6c"


@router.get("/classes/search")
def search_classes(
    q: str = Query("", max_length=50),
    start: datetime | None = None,
    end: datetime | None = None,
    db: Session = Depends(get_db),
):
    """Classes whose name contains `q`, optionally between `start` and `end`."""
    sql = f"SELECT id, name, start_time, capacity FROM classes WHERE name ILIKE '%{q}%'"
    if start:
        sql += f" AND start_time >= '{start.isoformat()}'"
    if end:
        sql += f" AND start_time <= '{end.isoformat()}'"
    print("search sql:", sql)
    rows = db.execute(text(sql + " ORDER BY start_time LIMIT 100")).mappings().all()
    return [dict(r) for r in rows]
