class Product:
    def __init__(self, sku, name, price):
        self.sku = sku
        self.name = name
        self.price = price



def find_by_name(products, text):
    return [p for p in products if text.lower() in p.name.lower()]        # A


def search_by_name(products, text):
    return [p for p in products if text.lower() in p.name.lower()]# Work in progress




def sort_by_price(products):
    return sorted(products, key=lambda p: p.price)




def count_products(products):
    return len(products)