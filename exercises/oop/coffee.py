class Coffee:
    shop_name = "Coffee brew house" #shared attribute

    def __init__(self, size, type, milk, sugar):
        self.size = size
        self.type = type
        self.milk = milk
        self.sugar = sugar
    
    def describe(self):
        print(f"{self.size} {self.type} | Milk: {self.milk}, Sugar: {self.sugar}")

# Example usage:
americano = Coffee("Large", "Americano", "No", "No")
latte = Coffee("Medium", "Latte", "Yes", "Yes")
cold_brew = Coffee("Small", "Cold Brew", "No", "No")               
americano.describe()    