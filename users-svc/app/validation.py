"""Validación de edad mínima para registrar usuarios."""

from datetime import date

MIN_AGE = 16


def age_on(birth: date, today: date) -> int:
    """Años cumplidos en `today`."""
    years = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        years -= 1
    return years


def validate_min_age(birth: date, today: date | None = None, minimum: int = MIN_AGE) -> None:
    """Lanza ValueError si la persona es menor que `minimum` o la fecha es futura."""
    today = today or date.today()
    if birth > today:
        raise ValueError("La fecha de nacimiento no puede ser futura")
    if age_on(birth, today) < minimum:
        raise ValueError(f"Edad mínima: {minimum} años")
