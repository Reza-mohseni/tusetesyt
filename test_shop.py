from shop import Product, find_by_name

def test_search():
    products = [Product("P001", "Laptop", 100)]
    assert len(find_by_name(products, "lap")) == 1