"""Search fitness classes by name and date range."""

from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import FitnessClass

router = APIRouter(tags=["classes"])

MAX_RESULTS = 100


@router.get("/classes/search")
def search_classes(
    q: str = Query("", max_length=50),
    start: datetime | None = None,
    end: datetime | None = None,
    db: Session = Depends(get_db),
):
    """Classes whose name contains `q`, optionally between `start` and `end`."""
    query = db.query(FitnessClass)
    if q:
        query = query.filter(FitnessClass.name.ilike(f"%{q}%"))
    if start:
        query = query.filter(FitnessClass.start_time >= start)
    if end:
        query = query.filter(FitnessClass.start_time <= end)
    classes = query.order_by(FitnessClass.start_time).limit(MAX_RESULTS).all()
    return [
        {"id": c.id, "name": c.name, "start_time": c.start_time, "capacity": c.capacity}
        for c in classes
    ]
