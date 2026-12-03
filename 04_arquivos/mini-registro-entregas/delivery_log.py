"""Read and append fictional deliveries in a CSV file."""

import csv
from datetime import date


FIELDS = ("date", "order_id", "neighborhood")
INVALID_HEADER = "The CSV must start with the header date,order_id,neighborhood."


def list_deliveries(path):
    """Return a list of dictionaries. A missing file is an empty list."""
    try:
        stream = path.open(encoding="utf-8", newline="")
    except FileNotFoundError:
        return []

    with stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames is None:
            return []
        if tuple(reader.fieldnames) != FIELDS:
            raise ValueError(INVALID_HEADER)

        deliveries = []
        for row in reader:
            if None in row or any(not row[field] for field in FIELDS):
                raise ValueError(f"Missing or unexpected values on CSV line {reader.line_num}.")
            deliveries.append(row)
        return deliveries


def register_delivery(path, delivery_date, order_id, neighborhood):
    """Validate the inputs and append a delivery without replacing existing rows."""
    try:
        parsed_date = date.fromisoformat(delivery_date)
    except ValueError:
        raise ValueError("Enter a valid date in YYYY-MM-DD format.") from None
    if parsed_date.isoformat() != delivery_date:
        raise ValueError("Enter a valid date in YYYY-MM-DD format.")

    order_id = order_id.strip()
    neighborhood = neighborhood.strip()
    if not order_id or not neighborhood:
        raise ValueError("Order ID and neighborhood are required.")

    deliveries = list_deliveries(path)
    if any(delivery["order_id"] == order_id for delivery in deliveries):
        raise ValueError(f"Order {order_id} already exists in the file.")

    needs_header = not path.exists() or path.stat().st_size == 0
    # Append mode does not insert a line break after an unterminated CSV row.
    needs_newline = False
    if not needs_header:
        with path.open("rb") as stream:
            stream.seek(-1, 2)
            needs_newline = stream.read(1) != b"\n"

    with path.open("a", encoding="utf-8", newline="") as stream:
        if needs_newline:
            stream.write("\n")
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow({"date": delivery_date, "order_id": order_id, "neighborhood": neighborhood})
