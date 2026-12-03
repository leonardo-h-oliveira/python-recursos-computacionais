# Inventory Tracker

A dictionary stores products by code, while a list records movements in order. The inventory starts empty and disappears when the program closes.

- Every product has a unique code, a name, and an initial balance of zero.
- Stock in increases the balance; stock out decreases it.
- Quantities must be positive integers. A withdrawal above the balance leaves both the inventory and the history unchanged.

Run `python main.py` in this folder:

1. Choose `1` and register product `P01` with the name `Pen`.
2. Choose `2`, enter `P01`, and add `5` units.
3. Choose `3`, enter `P01`, and remove `2` units.
4. Choose `4` and check for `P01: Pen | 3 units`. Option `5` shows both movements.

Run the tests with `python -B -m unittest discover -s tests -v`. On Windows, use `py` if that is how you start Python.

**Try it yourself:** Add a low-stock view showing products with fewer than three units. Test balances of two and three to check the boundary.
