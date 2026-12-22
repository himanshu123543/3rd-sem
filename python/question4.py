class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_info(self):
        print(f"price of {self.name} is Rs.{self.price}")


p1 = Product("phone", 10_000)
p2 = Product("laptop", 50_000)
p3 = Product("pen", 10)

p1.get_info()
p2.get_info()
p3.get_info()