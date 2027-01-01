def calculate_consumption(start_fuel_l, refuelled_l, remaining_fuel_l, distance_km):
    """Calculate fuel consumption in litres per 100 km."""
    values = (start_fuel_l, refuelled_l, remaining_fuel_l, distance_km)
    if any(value < 0 for value in values):
        raise ValueError("Fuel amounts and distance cannot be negative")
    if distance_km == 0:
        raise ValueError("Distance must be greater than zero")

    consumed_l = start_fuel_l + refuelled_l - remaining_fuel_l
    if consumed_l < 0:
        raise ValueError("Remaining fuel cannot exceed starting fuel plus refuelling")

    return consumed_l / distance_km * 100


if __name__ == "__main__":
    start = float(input("Starting fuel (L): "))
    refuelled = float(input("Fuel added during trip (L): "))
    remaining = float(input("Fuel remaining (L): "))
    distance = float(input("Distance travelled (km): "))
    result = calculate_consumption(start, refuelled, remaining, distance)
    print(f"Consumption: {result:.2f} L/100 km")
