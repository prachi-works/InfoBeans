class Train:
    def __init__(self, train_number, total_seats):
        if total_seats < 0:
            raise ValueError("Seats cannot be negative")
        self.train_number = train_number
        self.total_seats = total_seats
        self.booked_seats = 0

    def reserve_seat(self, count=1):
        if count <= 0:
            print("Enter a valid seat count")
            return False
        if self.booked_seats + count > self.total_seats:
            print("Not enough seats available")
            return False
        self.booked_seats += count
        return True

    def cancel_seat(self, count=1):
        if count <= 0 or count > self.booked_seats:
            print("Invalid cancellation")
            return False
        self.booked_seats -= count
        return True

    def display_available_seats(self):
        print("Train:", self.train_number)
        print("Available seats:", self.total_seats - self.booked_seats)


if __name__ == "__main__":
    train = Train(12951, 100)
    train.reserve_seat(4)
    train.display_available_seats()
    train.cancel_seat(1)
    train.display_available_seats()
