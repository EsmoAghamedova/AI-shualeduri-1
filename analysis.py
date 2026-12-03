def total_inventory_value(products: list) -> float:
    total = 0
    for i in products:
        total += i["price"] * i["quantity"]

    return total


def low_stock_list(products, limit=10):
    return [product for product in products if product["quantity"] < limit]

def group_by_category(products: list) -> dict:
    categories = {}

    for product in products:
        category = product["category"]
        categories.setdefault(category, []).append(product)
    
    return categories


def unique_categories(products: list) -> set:
    categories = set()
    for product in products:
        categories.add(product["category"])

    return categories


def sort_by_value(products: list) -> list:
    
    return sorted(
        products,
        key=lambda product: product["price"] * product["quantity"],
        reverse=True
    )


def build_report(products: list, out_of_stock: list) -> dict:
    report = {
        "total_value": total_inventory_value(products),
        "low_stock": low_stock_list(products),
        "out_of_stock": out_of_stock,
        "by_category": group_by_category(products)
    }

    return report
