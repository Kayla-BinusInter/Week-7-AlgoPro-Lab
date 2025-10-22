class Delivery:
    def __init__ (self, driver_name):
        self.driver_name = driver_name
        self.status = "parking"

    def start(self):
        self.status = "packing"
        print(f"{self.driver_name} is waiting for your food.")
        print(f"{self.driver_name} is on the way.")

    def calculate_time(self, distance):
        speed = 50
        time = distance / speed
        print (f"Your order will arrive in {time} minutes.")
        return time

    def delivered(self):
        print(f"Your order is complete! Food delivered by {self.driver_name}.")
    
    def current_status(self):
        print(f"Current Status: {self.status}")

class Car (Delivery):
    def __init__(self, driver_name, car_type):
        super().__init__(driver_name)
        self.car_type = car_type

    def time(self, distance):
        speed = 30
        time = distance / speed
        print(f"Your Food delivery that is being delivered by a car will arrive in {time} minutes.")
        return time
    
class Motor (Delivery):
    def __init__(self, driver_name, motor_type):
        super().__init__(driver_name)
        self.motor_type = motor_type

    def time(self, distance):
        speed = 40
        time = distance / speed
        print(f"Your Food delivery that is being delivered by a motor will arrive in {time} minutes.")
        return time

motor = Motor(driver_name="Elmo", motor_type="Yamaha")
car = Car(driver_name="Cookie Monster", car_type="Toyota")

go_delivery = [car, motor]
distance = 8.6

print(f"The distance that is needed to travel is {distance} km.")
for driver in go_delivery:
    driver.start()
    driver.time(distance) 
    driver.delivered()