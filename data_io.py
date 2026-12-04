import csv 
import json

class OutOfStockError(Exception):
    """გამონაკლისი: პროდუქტის მარაგი ნულის ტოლია."""


def check_stock(product):
    """თუ მარაგი 0_ია, ვისვრით OutOfStockError-ს."""
    if product["quantity"]==0:
        raise OutOfStockError(f"{product['name']} - მარაგი ამოწურულია")



def load_products(path):
    """კითხულობს CSV-ს, აბრუნებს (products, out_of_stock_names)."""
    products = []
    out_of_stock = []

    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                if None in row.values():
                    raise ValueError("ველი აკლია")

                product = {
                    "name": row["name"],
                    "price": float(row["price"]),
                    "quantity": int(row["quantity"]),
                    "category": row["category"]
                }
            except (KeyError, TypeError, ValueError) as error:
                print(f"გაფრთხილება: არასწორი მონაცემი, სტრიქონი გამოტოვებულია: {row} ({error})")
                continue

            try:
                check_stock(product)
            except OutOfStockError:
                out_of_stock.append(product["name"])
                continue

            products.append(product)

    return products, out_of_stock

def save_report(report, path):
    """წერს report ლექსიკონს JSON ფაილში (utf-8, ქართული სიმბოლოებით)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=4)