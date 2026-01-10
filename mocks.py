class MockBun:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_name(self):
        return self.name

    def get_price(self):
        return self.price

class MockIngredient:
    def __init__(self, type, name, price):
        self.type = type
        self.name = name
        self.price = price

    def get_type(self):
        return self.type
    
    def get_name(self):
        return self.name

    def get_price(self):
        return self.price