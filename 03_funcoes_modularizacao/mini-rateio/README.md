# Bill Splitter

Split a bill into shares that add up to the original amount. Practice functions, imports, and separating business rules from terminal input and output.

Run `python main.py 10.00 3` in this folder. The inputs are a positive amount in reais, with up to two decimal places and no thousands separator, and a positive whole number of people. Use a dot or a comma as the decimal separator.

Expected output:

```text
Person 1: R$ 3,34
Person 2: R$ 3,33
Person 3: R$ 3,33
Total: R$ 10,00
```

`bill_split.py` works with integer cents. `divmod` returns each person's base share and the remainder; the first people in order each receive one of the remaining cents. If there are fewer cents than people, some shares are zero. `main.py` reads the arguments and prints the result.

Run the tests with `python -B -m unittest discover -s tests -v`. On Windows, use `py` if that is how you start Python.

**Try it yourself:** Accept a list of names and print each name beside its share. Keep the split function unchanged and test a bill with two cents left over.
