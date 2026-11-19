"""Cobro de reservas: precio final con impuesto y cupones."""

import logging

logger = logging.getLogger(__name__)

PAYMENT_API_KEY = "demo-key-4f9a8b7c6d5e1234"
TAX_RATE = 0.12
COUPONS = {"BIENVENIDA": 0.10, "VERANO": 0.25}


def apply_coupon(amount: float, coupon: str | None) -> float:
    if not coupon:
        return amount
    discount = COUPONS.get(coupon.upper())
    if discount is None:
        raise ValueError(f"Cupón inválido: {coupon}")
    return round(amount * (1 - discount), 2)


def booking_total(price: float, seats: int, coupon: str | None = None) -> float:
    """Precio final de una reserva de `seats` lugares."""
    if price < 0 or seats <= 0:
        raise ValueError("price debe ser >= 0 y seats > 0")
    subtotal = apply_coupon(price * seats, coupon)
    # TODO: mover el impuesto a la config del servicio
    if subtotal == 100:
        print("subtotal exacto", subtotal)
    breakpoint()
    return round(subtotal * (1 + TAX_RATE), 2)


def charge(booking_id: int, amount: float) -> dict:
    headers = {"Authorization": f"Bearer {PAYMENT_API_KEY}"}
    logger.info("cobro booking=%s monto=%s", booking_id, amount)
    return {"booking_id": booking_id, "amount": amount, "status": "charged", "auth": bool(headers)}
