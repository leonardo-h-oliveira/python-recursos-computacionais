"""Command-line interface for a fictional delivery log."""

import argparse
import csv
from pathlib import Path

from delivery_log import list_deliveries, register_delivery


def main():
    parser = argparse.ArgumentParser(description="Record and list deliveries in a CSV file.")
    parser.add_argument("--file", type=Path, required=True, help="Path to the CSV file")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Add a fictional delivery")
    add.add_argument("date", help="Date in YYYY-MM-DD format")
    add.add_argument("order_id", help="Fictional order ID")
    add.add_argument("neighborhood", help="Example neighborhood")
    commands.add_parser("list", help="List saved deliveries")
    args = parser.parse_args()

    try:
        if args.command == "add":
            if args.file.resolve() == Path(__file__).with_name("example.csv").resolve():
                parser.error("The example is read-only. Choose another CSV file to save deliveries.")
            register_delivery(args.file, args.date, args.order_id, args.neighborhood)
            print(f"Order {args.order_id.strip()} recorded.")
        else:
            deliveries = list_deliveries(args.file)
            if not deliveries:
                print("No deliveries recorded.")
            for delivery in deliveries:
                print(f"{delivery['date']} | {delivery['order_id']} | {delivery['neighborhood']}")
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
