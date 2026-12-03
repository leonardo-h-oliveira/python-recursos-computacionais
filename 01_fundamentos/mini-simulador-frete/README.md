# Shipping Cost Simulator

Practice reading terminal input, converting text to numbers, and applying conditional rules. All rates are fictional; this is not a carrier quote.

| Rule | Rate |
| --- | ---: |
| Local destination | R$ 12,00 |
| Regional destination | R$ 20,00 |
| Package over 5 kg | + R$ 8,00 |
| Express delivery | + R$ 10,00 |

Weight must be greater than zero and at most 20 kg. Input accepts a dot or a comma as the decimal separator.

Run `python main.py` in this folder and enter `5,5`, `regional`, and `y`. The result should be `Estimated shipping: R$ 38,00`.

Run the tests with `python -B -m unittest discover -s tests -v`. On Windows, use `py` if that is how you start Python.

**Try it yourself:** Add a national destination with a base rate of R$ 30,00. Write a test showing that a 5 kg national package with standard delivery costs exactly the base rate.
