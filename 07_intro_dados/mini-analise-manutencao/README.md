# Maintenance Event Analysis

A new practice project using synthetic data, not thesis data or results. It validates CSV input, groups maintenance events by machine, and reports event counts, observed failures, downtime, and the fraction of events that failed.

## Run

From this folder, on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
```

On Linux or macOS, create the environment with `python3 -m venv .venv` and use `./.venv/bin/python` for the remaining commands.

With no arguments, the program reads `events.csv`. To pass another file, add its path after `main.py`. The CSV must contain `machine,outcome,downtime_min` and use either `normal` or `failure` for each outcome. The sample has four events, two failures, and 20 minutes of downtime on Line A, giving a failure rate of 50.0%. That number describes the sample; it does not predict future failures.

**Try it yourself:** Add a command-line option to sort by downtime without changing the input file. Start by writing a test with two machines.
