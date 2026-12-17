class Person:
    def __init__(self, email, fname, lname, age, gender):
        self.email       = email
        self.first_name  = fname
        self.last_name   = lname
        self.age         = age
        self.gender      = gender


class Customer:
    id_counter = 1000
    def __init__(self, person):
        self.customer_id    = Customer.id_counter
        Customer.id_counter += 1
        self.person         = person
        self.order          = []

class Order:
    def __init__(self, item, quantity, price):
        self.item       = item
        self.quantity   = quantity
        self.price      = price


# DICTIONARIES
persons             = {}
customers           = {}
person_to_customer  = {}


# FUNCTIONS

def add_person():
    email = input("Enter email: ")
    if email in persons:
        print("Email already exists")
        return
    fname   = input("Enter first name: ")
    lname   = input("Enter last name: ")
    age     = int(input("Enter age: "))
    gender  = input("Enter gender: ")
    person  = Person(email, fname, lname, age, gender)
    persons[email] = person
    print("Person added successfully")
    print("==============================")


def create_customer(email):

    # CHECK PERSON EXISTS
    if email not in persons:
        print("Person not found")
        return

    # CHECK CUSTOMER EXISTS
    if email in person_to_customer:
        print("Customer already exists")
        return

    person = persons[email]
    customer = Customer(person)
    customers[customer.customer_id] = customer
    person_to_customer[email] = customer.customer_id
    print("Customer added successfully")
    print("Customer ID:", customer.customer_id)


# TEST

while True:
    add_person()
    choice = input("Add another person? y/n : ")
    if choice.lower() != 'y':
        break

create_customer("torus@mail.com")