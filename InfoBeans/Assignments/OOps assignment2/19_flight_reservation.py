class Flight:
    def __init__(self, flight_number, total_seats):
        if total_seats < 0:
            raise ValueError("Seats cannot be negative")
        self.flight_number = flight_number
        self.total_seats = total_seats
        self.booked_seats = 0

    def book_ticket(self, count=1):
        if count <= 0:
            print("Enter a valid ticket count")
            return False
        if self.booked_seats + count > self.total_seats:
            print("Booking failed: no sufficient seats")
            return False
        self.booked_seats += count
        print(count, "ticket(s) booked")
        return True

    def cancel_ticket(self, count=1):
        if count <= 0 or count > self.booked_seats:
            print("Invalid cancellation")
            return False
        self.booked_seats -= count
        print(count, "ticket(s) cancelled")
        return True

    def display_seats(self):
        print("Flight:", self.flight_number)
        print("Total seats:", self.total_seats)
        print("Booked seats:", self.booked_seats)
        print("Available seats:", self.total_seats - self.booked_seats)


if __name__ == "__main__":
    flight = Flight("AI202", 150)
    flight.book_ticket(3)
    flight.display_seats()
    flight.cancel_ticket(1)
    flight.display_seats()
