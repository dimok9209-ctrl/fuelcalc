"""Fuel consumption calculations and interactive command-line interface."""

from __future__ import annotations

import math
from collections.abc import Iterable


def _as_non_negative_number(name: str, value: float) -> float:
    """Convert a numeric input to float and validate it."""
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a number")
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be a number") from exc
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    if number < 0:
        raise ValueError(f"{name} cannot be negative")
    return number


def calculate_consumption(
    start_fuel_l: float,
    refuelled_l: float | Iterable[float],
    remaining_fuel_l: float,
    distance_km: float,
) -> float:
    """Return average fuel consumption in litres per 100 km.

    refuelled_l may be one number (backwards compatible) or an iterable
    containing the volumes of individual refuelling stops.
    """
    start = _as_non_negative_number("Starting fuel", start_fuel_l)
    remaining = _as_non_negative_number("Remaining fuel", remaining_fuel_l)
    distance = _as_non_negative_number("Distance", distance_km)

    if distance == 0:
        raise ValueError("Distance must be greater than zero")

    if isinstance(refuelled_l, (str, bytes)):
        raise ValueError("Refuelling must be a number or an iterable of numbers")
    if isinstance(refuelled_l, Iterable):
        refuels = [
            _as_non_negative_number("Refuelling amount", amount)
            for amount in refuelled_l
        ]
        refuelled = sum(refuels)
    else:
        refuelled = _as_non_negative_number("Refuelling amount", refuelled_l)

    available = start + refuelled
    if remaining > available:
        raise ValueError(
            "Remaining fuel cannot exceed starting fuel plus refuelling"
        )

    return (available - remaining) / distance * 100


def parse_decimal(value: str) -> float:
    """Parse a user-entered number, accepting either comma or dot decimals."""
    normalized = value.strip().replace(",", ".")
    if not normalized:
        raise ValueError("The value cannot be empty")
    return float(normalized)


def main() -> None:
    """Run the interactive calculator."""
    print("FuelCalc — расчёт расхода топлива")
    try:
        start = parse_decimal(input("Начальный остаток топлива, л: "))
        raw_refuels = input(
            "Дозаправки через точку с запятой (например, 200; 300; 150), л: "
        )
        refuels = (
            [parse_decimal(item) for item in raw_refuels.split(";") if item.strip()]
            if raw_refuels.strip()
            else []
        )
        remaining = parse_decimal(input("Конечный остаток топлива, л: "))
        distance = parse_decimal(input("Пробег, км: "))
        result = calculate_consumption(start, refuels, remaining, distance)
    except (ValueError, EOFError) as exc:
        print(f"Ошибка: {exc}")
        raise SystemExit(2) from exc

    print(f"Израсходовано: {start + sum(refuels) - remaining:.2f} л")
    print(f"Средний расход: {result:.2f} л/100 км")


if __name__ == "__main__":
    main()
