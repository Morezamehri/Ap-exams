from src.car import Car

def test_car_init():
    # Create an instance of the Car class
    car = Car(name="Honda", model="Civic")
    
    # Check if the attributes are set correctly
    assert car.name == "Honda"
    assert car.model == "Civic"
    
def test_car_str():
    # Create an instance of the Car class
    car = Car(name="Toyota", model="Corolla")
    
    # Check if the __str__ method returns the expected string
    expected_output = "Car Name: Toyota, Model: Corolla"
    assert str(car) == expected_output
    
    
