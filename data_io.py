import csv

class OutOfStockError(Exception):
    """გამონაკლისი: პროდუქტის მარაგი ნულის ტოლია."""


def check_stock(product):
    """თუ მარაგი 0_ია, ვისვრით OutOfStockError-ს."""
    if product["quantity"]==0:
        raise OutOfStockError(f"{product['name']} - მარაგი ამოწურულია")