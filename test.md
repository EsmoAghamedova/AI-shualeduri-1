# Inventory Program Test Plan

Run the program from the project folder:

```bash
python main.py
```

## Tests

| Test | What to check | Expected result |
|---|---|---|
| Load the sample inventory | Run the program with `data/inventory.csv`. | The inventory is displayed and the program finishes without an error. |
| Calculate total value | Check the report printed by the program and `data/report.json`. | `total_value` is `724.0` (price multiplied by quantity for products in stock). |
| Find low-stock products | Check the `low_stock` list in the report. | It contains ყველი, შოკოლადი, and ყავა, each with a quantity below 10. |
| Handle an out-of-stock product | Check the `out_of_stock` list. | It contains ზეთი. The product is excluded from the in-stock products and total value. |
| Group by category | Check `by_category` in the report. | Products are grouped under their category names. For example, რძის პროდუქტები contains რძე and ყველი. |
| Save Georgian text | Open `data/report.json` after running the program. | The file is valid JSON and Georgian product names display correctly. |
| Skip invalid numeric data | In a temporary copy of the CSV, replace a product's price with `abc`, then run the program with that copy. | A warning is printed, that row is skipped, and the other rows are still processed. |

## Sample report checks

- Total inventory value: `724.0`
- Low-stock products: `3`
- Out-of-stock products: `["ზეთი"]`
- Number of categories represented by in-stock products: `9`
