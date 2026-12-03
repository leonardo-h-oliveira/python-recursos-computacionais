"""Estimate shipping in Brazilian reais using fictional rates."""

from math import isfinite


def calculate_shipping(weight_kg, destination, express):
    """Apply base rates and surcharges without reading from the terminal."""
    if not isfinite(weight_kg) or not 0 < weight_kg <= 20:
        raise ValueError("Weight must be greater than zero and at most 20 kg.")

    if destination == "local":
        rate = 12
    elif destination == "regional":
        rate = 20
    else:
        raise ValueError("Choose a local or regional destination.")

    if weight_kg > 5:
        rate += 8
    if express:
        rate += 10

    return rate


def main():
    try:
        weight_text = input("Package weight (kg): ").strip().replace(",", ".")
        try:
            weight_kg = float(weight_text)
        except ValueError:
            raise ValueError("Enter a numeric weight.") from None

        destination = input("Destination (local/regional): ").strip().lower()
        choice = input("Express delivery (y/n): ").strip().lower()
        if choice not in ("y", "n"):
            raise ValueError("Answer y or n for express delivery.")

        rate = calculate_shipping(weight_kg, destination, express=(choice == "y"))
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    amount = f"{rate:.2f}".replace(".", ",")
    print(f"Estimated shipping: R$ {amount}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
