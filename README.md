# 🛒 მაღაზიის ინვენტარის სისტემა

## მიმოხილვა

Python-ის კონსოლური პროგრამა მცირე მაღაზიის საწყობის სამართავად. პროგრამა კითხულობს პროდუქტების მონაცემებს CSV ფაილიდან, ითვლის საწყობის საერთო ღირებულებას, აღმოაჩენს დაბალი მარაგის და ამოწურულ პროდუქტებს, ჰყოფს პროდუქტებს კატეგორიებად და საბოლოო ანგარიშს ინახავს JSON ფაილში.

ეს არის **პირველი შუალედური პროექტი (ლექცია 8, პროექტი 4)**, რომელიც აერთიანებს ბლოკ 1-ის მთელ მასალას (ლექცია 1–7).

## შესაძლებლობები

- პროდუქტების წაკითხვა `inventory.csv`-დან `csv.DictReader`-ით
- `price`-სა და `quantity`-ის გადაყვანა სათანადო რიცხვით ტიპებში (CSV ყველაფერს სტრიქონად კითხულობს)
- საკუთარი გამონაკლისი `OutOfStockError` იმ პროდუქტებისთვის, რომელთა რაოდენობაც 0-ია
- შეცდომის შემდეგ დანარჩენი პროდუქტების დამუშავების გაგრძელება
- საწყობის საერთო ღირებულების გამოთვლა (ფასი × რაოდენობა)
- დაბალი მარაგის პროდუქტების პოვნა (რაოდენობა < 10) list comprehension-ით
- პროდუქტების დაჯგუფება კატეგორიების მიხედვით ლექსიკონით
- საბოლოო ანგარიშის შენახვა `report.json`-ში (UTF-8, ქართული ტექსტის მხარდაჭერით)

## პროექტის სტრუქტურა

```
inventory_project/
├── data/
│   ├── inventory.csv      # შესატანი მონაცემები
│   └── report.json        # გენერირებული ანგარიში
├── data_io.py             # ფაილებთან მუშაობა და გამონაკლისები
├── analysis.py            # გამოთვლები და დაჯგუფება
├── main.py                # საწყისი ფაილი
├── test.md                # ტესტ-სცენარები
└── README.md
```

## მოთხოვნები

- Python 3.9 ან უფრო ახალი
- გარე ბიბლიოთეკები არ არის საჭირო (მხოლოდ სტანდარტული: `csv`, `json`)

## როგორ გავუშვათ

```bash
cd inventory_project
python main.py
```

## შესატანი ფორმატი

`data/inventory.csv` (UTF-8):

```csv
name,price,quantity,category
რძე,2.50,25,რძის პროდუქტები
პური,1.20,40,საცხობი
ყველი,12.00,8,რძის პროდუქტები
ზეთი,7.80,0,საკვები
შოკოლადი,3.00,5,ტკბილეული
წყალი,1.00,60,სასმელი
ვაშლი,3.50,20,ხილი
კარტოფილი,2.00,30,ბოსტნეული
ქათმის ხორცი,14.50,12,ხორცი
ყავა,8.90,7,სასმელი
მაკარონი,2.40,18,საკვები
საპონი,2.20,15,საყოფაცხოვრებო
```

## გამოტანის ფორმატი

`data/report.json`:

```json
{
  "total_value": 0.0,
  "low_stock": [],
  "out_of_stock": [],
  "by_category": {}
}
```

## ძირითადი ფუნქციები

| ფუნქცია | მოდული | აღწერა |
|---|---|---|
| `load_products(path)` | `data_io.py` | კითხულობს CSV-ს, გარდაქმნის ტიპებს, ამუშავებს შეცდომებს |
| `check_stock(product)` | `data_io.py` | თუ რაოდენობა 0-ია, აგდებს `OutOfStockError`-ს |
| `save_report(report, path)` | `data_io.py` | წერს ანგარიშს JSON-ში |
| `total_inventory_value(products)` | `analysis.py` | აბრუნებს ყველა პროდუქტის ჯამურ ღირებულებას |
| `low_stock_list(products, limit=10)` | `analysis.py` | აბრუნებს დაბალი მარაგის პროდუქტებს |
| `group_by_category(products)` | `analysis.py` | აბრუნებს `{კატეგორია: [პროდუქტები]}` |
| `build_report(products, out_of_stock)` | `analysis.py` | აგებს საბოლოო ანგარიშის ლექსიკონს |

## გუნდი და ამოცანების განაწილება

| წევრი | პასუხისმგებლობა | ფაილები |
|---|---|---|
| **პირი A** | CSV ფაილი, საკუთარი გამონაკლისი, ჩატვირთვა, შეცდომების დამუშავება, JSON-ში შენახვა | `data_io.py`, `inventory.csv` |
| **პირი B** | გამოთვლები, დაბალი მარაგის სია, დაჯგუფება, დალაგება, ფორმატირებული გამოტანა, მენიუ | `analysis.py` |
| **ორივე** | `main.py`-ის ინტეგრაცია, ტესტები, code review, საბოლოო შეჯამება | `main.py`, `test.md` |

## გამოყენებული კონცეფციები

ცვლადები და ოპერატორები · სტრიქონები და f-string · სია და ტუპლი · ლექსიკონი და სიმრავლე · `if/elif/else` · `for` და `while` ციკლები · ფუნქციები, `lambda`, `sorted()` · `try/except/raise` · საკუთარი გამონაკლისი · list comprehension · CSV და JSON ფაილებთან მუშაობა · `encoding="utf-8"`

## ტესტ-სცენარები

| # | სცენარი | მოსალოდნელი შედეგი |
|---|---|---|
| 1 | ნორმალური CSV 12 პროდუქტით | ჯამი სწორია, `report.json` შეიქმნა |
| 2 | პროდუქტი `quantity = 0` | `OutOfStockError` დაიჭირება, დანარჩენი მუშავდება |
| 3 | `price = "abc"` | `ValueError` დამუშავდა, პროგრამა აგრძელებს მუშაობას |
| 4 | `inventory.csv` არ არსებობს | გასაგები შეტყობინება, პროგრამა არ ინგრევა |
| 5 | ქართული სიმბოლოები | სწორად იწერება და იკითხება (UTF-8) |

## შეჯამება

-

---

# 🛒 Store Inventory System

## Overview

A command-line Python program for managing a small store's inventory. It reads product data from a CSV file, calculates the total value of the warehouse, detects low-stock and out-of-stock products, groups products by category, and saves a final report to a JSON file.

This is the **First Midterm Project (Lecture 8, Project 4)** and combines everything from Block 1 (Lectures 1–7).

## Features

- Reads products from `inventory.csv` using `csv.DictReader`
- Converts `price` and `quantity` to proper numeric types (CSV reads everything as strings)
- Custom exception `OutOfStockError` for products with quantity 0
- Continues processing the remaining products after an error
- Calculates total inventory value (price × quantity)
- Finds low-stock products (quantity < 10) with a list comprehension
- Groups products by category using a dictionary
- Saves the final report to `report.json` (UTF-8, Georgian text supported)

## Project Structure

```
inventory_project/
├── data/
│   ├── inventory.csv      # input data
│   └── report.json        # generated report
├── data_io.py             # file handling and exceptions
├── analysis.py            # calculations and grouping
├── main.py                # entry point
├── test.md                # test scenarios
└── README.md
```

## Requirements

- Python 3.9 or newer
- No external libraries (only the standard library: `csv`, `json`)

## How to Run

```bash
cd inventory_project
python main.py
```

## Input Format

`data/inventory.csv` (UTF-8):

```csv
name,price,quantity,category
რძე,2.50,25,რძის პროდუქტები
პური,1.20,40,საცხობი
ყველი,12.00,8,რძის პროდუქტები
ზეთი,7.80,0,საკვები
შოკოლადი,3.00,5,ტკბილეული
წყალი,1.00,60,სასმელი
ვაშლი,3.50,20,ხილი
კარტოფილი,2.00,30,ბოსტნეული
ქათმის ხორცი,14.50,12,ხორცი
ყავა,8.90,7,სასმელი
მაკარონი,2.40,18,საკვები
საპონი,2.20,15,საყოფაცხოვრებო
```

## Output Format

`data/report.json`:

```json
{
  "total_value": 0.0,
  "low_stock": [],
  "out_of_stock": [],
  "by_category": {}
}
```

## Main Functions

| Function | Module | Description |
|---|---|---|
| `load_products(path)` | `data_io.py` | Reads the CSV, converts types, handles errors |
| `check_stock(product)` | `data_io.py` | Raises `OutOfStockError` if quantity is 0 |
| `save_report(report, path)` | `data_io.py` | Writes the report to JSON |
| `total_inventory_value(products)` | `analysis.py` | Returns the total value of all products |
| `low_stock_list(products, limit=10)` | `analysis.py` | Returns products with low stock |
| `group_by_category(products)` | `analysis.py` | Returns `{category: [products]}` |
| `build_report(products, out_of_stock)` | `analysis.py` | Builds the final report dictionary |

## Team and Task Distribution

| Member | Responsibility | Files |
|---|---|---|
| **Person A** | CSV file, custom exception, loading, error handling, saving JSON | `data_io.py`, `inventory.csv` |
| **Person B** | Calculations, low-stock list, grouping, sorting, formatted output, menu | `analysis.py` |
| **Both** | `main.py` integration, tests, code review, final summary | `main.py`, `test.md` |

## Concepts Used

Variables and operators · strings and f-strings · lists and tuples · dictionaries and sets · `if/elif/else` · `for` and `while` loops · functions, `lambda`, `sorted()` · `try/except/raise` · custom exceptions · list comprehension · CSV and JSON file handling · `encoding="utf-8"`

## Test Scenarios

| # | Scenario | Expected result |
|---|---|---|
| 1 | Normal CSV with 12 products | Correct total, `report.json` created |
| 2 | Product with `quantity = 0` | `OutOfStockError` caught, others still processed |
| 3 | `price = "abc"` | `ValueError` handled, program keeps running |
| 4 | `inventory.csv` missing | Clear message, no crash |
| 5 | Georgian characters | Saved and read correctly (UTF-8) |

## Summary
-
