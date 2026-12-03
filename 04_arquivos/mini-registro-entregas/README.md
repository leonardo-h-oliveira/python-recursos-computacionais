# Delivery Log

Add and list fictional deliveries in a CSV file. Practice resource handling with `with`, reading and appending rows, and validating data.

## Run

In this folder:

```text
python main.py --file example.csv list
```

Expected output:

```text
2026-12-01 | E-001 | Downtown
2026-12-02 | E-002 | Oak Gardens
```

Use a different file to add deliveries. The program does not let you add rows to `example.csv`.

```text
python main.py --file practice.csv add 2026-12-03 E-003 "Gardens, sector 1"
python main.py --file practice.csv list
```

The inputs are a date in `YYYY-MM-DD` format, a unique order ID, and a neighborhood. The first entry creates the `date,order_id,neighborhood` header without overwriting earlier records. The CSV module quotes fields containing commas. Use only fictional records without customer contact or address information.

## Test

Run `python -B -m unittest discover -s tests -v`. The tests only write to temporary directories. On Windows, use `py` if that is how you start Python.

**Try it yourself:** Add an optional `list --neighborhood Downtown` filter. Test a neighborhood that appears in the file and one that does not.
