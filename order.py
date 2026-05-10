class Person:
    def __init__(self, fname, lname, age, gender):
        self.first_name = fname
        self.last_name = lname
        self.age = age
        self.gender = gender

class Customer:
    id_counter = 1000
    def __init__(self, person):
        self.customer_id = Customer.id_counter
        Customer.id_counter += 1

        self.person = person
        self.order = None

class Order:
    def __init__(self, item, quantity, price):
        self.item = item
        self.quantity = quantity
        self.price = price

#main
p1 = Person("John", "Doe", 30, "Male")
c1 = Customer(p1)

print(c1.customer_id)
print(c1.person.first_name)