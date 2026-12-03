# Class Report Card

A new practice project based on the original grade-average exercise. It adds an attendance rule and produces a class report. All data and thresholds are fictional and do not represent UNIFAL-MG policy.

Run `python main.py` in this folder. The demonstration uses three students from `SAMPLE_CLASS` and prints each average, status, and the summary `Passed: 1/3`.

Passing requires at least 75% attendance and a grade average of at least 6.0 out of 10. If a student falls below both thresholds, the result cites attendance first.

Run the tests with `python -B -m unittest discover -s tests -v`. On Windows, use `py` if that is how you start Python. No third-party dependencies are required.

**Try it yourself:** Add a retake status for students with sufficient attendance and an average between 4 and 6. Define how to handle both boundaries and write tests before changing the rule.
