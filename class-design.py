# Assignment 1: Smartphone Class

# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child Class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, battery):
        super().__init__(brand, model)  # Inherit from Device
        self.__battery = battery        # Encapsulation (private attribute)
        self.os = os
    
    def use(self, hours):
        if self.__battery - hours >= 0:
            self.__battery -= hours
            print(f"{self.model} used for {hours}h. Battery left: {self.__battery}h")
        else:
            print("Battery too low! Please recharge ")
    
    def recharge(self):
        self.__battery = 100
        print(f"{self.model} fully recharged ")

    def get_battery(self):
        return self.__battery

# Example Usage
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 100)
phone2 = Smartphone("Samsung", "Galaxy S24", "Android", 80)

print(phone1.device_info())  # Apple iPhone 15
phone1.use(5)                # iPhone 15 used for 5h. Battery left: 95h
print(phone2.get_battery())  # 80
phone1.recharge()            # iPhone 15 fully recharged
