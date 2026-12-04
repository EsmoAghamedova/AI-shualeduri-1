import sys

from data_io import load_products, save_report

from analysis import build_report, print_inventory, unique_categories


def main() -> int:
    # UTF-8 უზრუნველყოფს ქართული ტექსტის სწორად გამოტანას კონსოლში.
    reconfigure_stdout = getattr(sys.stdout, "reconfigure", None)
    if reconfigure_stdout is not None:
        reconfigure_stdout(encoding="utf-8")

    # CSV-დან ვკითხულობთ პროდუქტებს; მარაგის გარეშე სახელები ცალკე ინახება.
    try:
        products, out_of_stock = load_products("data/inventory.csv")
    except FileNotFoundError as error:
        print(f"Error loading inventory: {error}")
        return 1

    # ჯერ ვაჩვენებთ მარაგში არსებულ პროდუქტებს.
    print("\n===== INVENTORY =====")
    print_inventory(products)

    # ვითვლით ანგარიშს და ვაჩვენებთ ძირითად შედეგებს.
    report = build_report(products, out_of_stock)
    print("\n===== INVENTORY REPORT =====")
    print(f"Total inventory value: {report['total_value']:.2f}")
    print(f"Low stock products: {len(report['low_stock'])}")
    print(f"Unique categories: {len(unique_categories(products))}")

    # ანგარიშს JSON ფაილში ვინახავთ.
    save_report(report, "data/report.json")
    print("\nReport saved successfully!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
