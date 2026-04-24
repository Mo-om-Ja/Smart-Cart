class ProductDB:
    def __init__(self):
        
        self.products = {
            "123456": {"name": "Milk", "price": 5},
            "111222": {"name": "Bread", "price": 2},
            "999888": {"name": "Juice", "price": 7}
        }

    def get_product(self, barcode):
        return self.products.get(barcode, None)