# Parent Class
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.__price = price   # Encapsulation (private attribute)

    # Getter for price
    def get_price(self):
        return self.__price
    
    # Setter for price (with validation)
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")

    def phone_info(self):
        return f"{self.brand} {self.model} costs ${self.__price}"
    

# Child Class (Inheritance)
class SmartphonePro(Smartphone):
    def __init__(self, brand, model, price, camera_mp):
        super().__init__(brand, model, price)
        self.camera_mp = camera_mp

    # Polymorphism: overriding phone_info()
    def phone_info(self):
        return f"{self.brand} {self.model} Pro with {self.camera_mp}MP camera costs ${self.get_price()}"


# Testing the classes
phone1 = Smartphone("Samsung", "Galaxy A55", 450)
phone2 = SmartphonePro("Apple", "iPhone 15", 1200, 48)

print(phone1.phone_info())
print(phone2.phone_info())

phone1.set_price(500)
print(phone1.phone_info())
