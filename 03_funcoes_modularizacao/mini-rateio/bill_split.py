"""Split a bill without rounding amounts in Brazilian reais."""


def parse_cents(text):
    """Convert '10.50' or '10,50' to 1050; grouping separators are not supported."""
    parts = text.strip().replace(",", ".").split(".")
    if (
        len(parts) > 2
        or not parts[0].isascii()
        or not parts[0].isdecimal()
    ):
        raise ValueError("Enter an amount like 10.50, without R$ or a thousands separator.")

    fraction = parts[1] if len(parts) == 2 else "00"
    if not fraction.isascii() or not fraction.isdecimal() or len(fraction) > 2:
        raise ValueError("Enter one or two digits after the decimal separator.")

    cents = int(parts[0]) * 100 + int(fraction.ljust(2, "0"))
    if cents == 0:
        raise ValueError("The total must be greater than zero.")
    return cents


def split_bill(total_cents, people):
    """Hand out the remaining cents one at a time, starting with the first person."""
    if total_cents <= 0 or people <= 0:
        raise ValueError("The total and number of people must be positive.")

    base_share, remainder = divmod(total_cents, people)
    shares = []
    for index in range(people):
        share = base_share
        if index < remainder:
            share += 1
        shares.append(share)
    return shares


def format_reais(cents):
    reais, remainder = divmod(cents, 100)
    return f"R$ {reais},{remainder:02d}"
