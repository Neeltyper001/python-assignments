class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model        
        self.speed = 0
        self.state = "not running"
    
    def start(self):
        self.state = "running"

    def stop(self):
        self.state = "running"
        self.speed = 0

    def accelerate(self, n):
        if self.state == "running":
            self.speed += n
    
        else: print("Start the car first")

    def brake(self, n):
        if self.speed < n:
            self.speed = 0
        
        else: self.speed -= self.speed - n

    def status(self):
        print(f"{self.brand} | {self.model} | {self.speed} | {self.state}")


if __name__ == "__main__":
    c = Car("Toyota", "Fortuner")
    c.accelerate(20)     # Start the car first
    c.start()
    c.accelerate(50)
    c.brake(80)
    c.status()


    c = Car("Hyundai", "Creta")
    c.accelerate(28)     # Start the car first
    c.start()
    c.accelerate(50)
    c.brake(80)
    c.status()