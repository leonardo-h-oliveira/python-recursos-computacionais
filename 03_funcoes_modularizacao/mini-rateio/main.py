"""Command-line interface for splitting a bill in cents."""

import argparse

from bill_split import format_reais, parse_cents, split_bill


def main():
    parser = argparse.ArgumentParser(description="Split a bill in cents.")
    parser.add_argument("total", help="Total in reais, with no thousands separator (e.g. 10.00)")
    parser.add_argument("people", type=int, help="Number of people")
    args = parser.parse_args()

    try:
        total = parse_cents(args.total)
        shares = split_bill(total, args.people)
    except ValueError as error:
        parser.error(str(error))

    for number, share in enumerate(shares, start=1):
        print(f"Person {number}: {format_reais(share)}")
    print(f"Total: {format_reais(sum(shares))}")


if __name__ == "__main__":
    main()
