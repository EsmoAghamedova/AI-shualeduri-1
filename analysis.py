def total_inventory_value(products: list) -> float:
    # თითოეული პროდუქტის ფასს ვამრავლებთ რაოდენობაზე და ვაგროვებთ ჯამს.
    total = 0
    for i in products:
        total += i["price"] * i["quantity"]

    return total


def low_stock_list(products, limit=10):
    # ვტოვებთ მხოლოდ იმ პროდუქტებს, რომელთა რაოდენობაც ზღვარზე ნაკლებია.
    return [product for product in products if product["quantity"] < limit]


def group_by_category(products: list) -> dict:
    # თითოეულ პროდუქტს მისი კატეგორიის შესაბამის სიაში ვამატებთ.
    categories = {}

    for product in products:
        category = product["category"]
        categories.setdefault(category, []).append(product)

    return categories


def unique_categories(products: list) -> set:
    # set-ში თითოეული კატეგორიის სახელი მხოლოდ ერთხელ ინახება.
    categories = set()
    for product in products:
        categories.add(product["category"])

    return categories


def sort_by_value(products: list) -> list:
    # პროდუქტებს მარაგის ღირებულების მიხედვით, კლებადობით ვალაგებთ.
    return sorted(
        products,
        key=lambda product: product["price"] * product["quantity"],
        reverse=True,
    )


def build_report(products: list, out_of_stock: list) -> dict:
    # ანგარიშში ვაერთიანებთ გამოთვლილ შედეგებსა და ამოწურული პროდუქტების სახელებს.
    return {
        "total_value": total_inventory_value(products),
        "low_stock": low_stock_list(products),
        "out_of_stock": out_of_stock,
        "by_category": group_by_category(products),
    }


def print_inventory(products: list) -> None:
    # პროდუქტებს კონსოლში სვეტებად დალაგებულად ვაჩვენებთ.
    print(f"{'Name':<15} {'Price':>10} {'Quantity':>10} {'Category':>15}")
    print("-" * 55)

    for product in products:
        print(
            f"{product['name']:<15} "
            f"{product['price']:>10.2f} "
            f"{product['quantity']:>10} "
            f"{product['category']:>15}"
        )
