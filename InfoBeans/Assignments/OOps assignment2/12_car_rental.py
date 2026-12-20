class Car:
    def __init__(self, car_number, model, rental_price_per_day):
        self.car_number = car_number
        self.model = model
        self.rental_price_per_day = rental_price_per_day
        self.is_available = True

    def rent_car(self):
        if not self.is_available:
            print("Car is not available")
            return False
        self.is_available = False
        print("Car rented successfully")
        return True

    def return_car(self):
        if self.is_available:
            print("Car is already available")
            return False
        self.is_available = True
        print("Car returned")
        return True

    def calculate_rent(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")
        return self.rental_price_per_day * days


if __name__ == "__main__":
    car = Car("MP04AB1234", "Swift", 1500)
    if car.rent_car():
        print("Rent for 3 days:", car.calculate_rent(3))
    car.return_car()
