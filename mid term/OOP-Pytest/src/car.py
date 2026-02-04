class Car:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    
    def __str__(self):
        return f"Car Name: {self.name}, Model: {self.model}"
    