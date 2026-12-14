# Class and object
class Car:
    def __init__(self, name, branch, color):
        self.name = name
        self.branch = branch
        self.color = color

    def drive(self):
        print(f"Driving {self.name}, {self.branch}, {self.color}")


kiaMorning = Car("Kia Morning", "Kia", "Blue")
kiaMorning.drive()
