class Movie:
    def __init__(self, movie_name, total_seats):
        if total_seats < 0:
            raise ValueError("Seats cannot be negative")
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.available_seats = total_seats

    def book_tickets(self, count):
        if count <= 0:
            print("Enter a valid ticket count")
            return False
        if count > self.available_seats:
            print("Not enough seats available")
            return False
        self.available_seats -= count
        print(count, "ticket(s) booked")
        return True

    def cancel_tickets(self, count):
        if count <= 0 or count > self.total_seats - self.available_seats:
            print("Invalid cancellation count")
            return False
        self.available_seats += count
        print(count, "ticket(s) cancelled")
        return True

    def display_seats(self):
        print("Movie:", self.movie_name)
        print("Available seats:", self.available_seats)


if __name__ == "__main__":
    movie = Movie("3 Idiots", 100)
    movie.book_tickets(4)
    movie.display_seats()
    movie.cancel_tickets(2)
    movie.display_seats()
