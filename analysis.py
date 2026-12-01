def total_inventory_value(products: list) -> float:
    total = 0
    for i in products:
        total += i["price"] * i["quantity"]

    return total


def low_stock_list(products, limit=10):
    low_stock = []
    for product in products:
        if product["quantity"] < limit:
            low_stock.append(product)
    return low_stock


def group_by_category(products):
    pass


def unique_categories(products):
    pass


def sort_by_value(products):
    pass


def build_report(products, out_of_stock):
    pass
