# 19. Write a Java program to create a class with methods to search for flights and hotels, and to book and cancel reservations.
class TravelBooking:

    def __init__(self):
        self.__flights = ['Indore to Delhi', 'Bhopal to Mumbai',
                          'Delhi to Bangalore']

        self.__hotels = ['Taj Hotel', 'Radisson Hotel',
                         'Lemon Tree Hotel']

        self.__reservations = []

    # Search Flights
    def search_flights(self, flight_name):
        if flight_name in self.__flights:
            print(f'{flight_name} is available.')
        else:
            print('Flight not found!')

    # Search Hotels
    def search_hotels(self, hotel_name):
        if hotel_name in self.__hotels:
            print(f'{hotel_name} is available.')
        else:
            print('Hotel not found!')

    # Book Reservation
    def book_reservation(self, item):
        if item in self.__flights or item in self.__hotels:
            self.__reservations.append(item)
            print(f'{item} booked successfully!')
        else:
            print('Item not available!')

    # Cancel Reservation
    def cancel_reservation(self, item):
        if item in self.__reservations:
            self.__reservations.remove(item)
            print(f'{item} reservation cancelled!')
        else:
            print('Reservation not found!')

    # Display Reservations
    def show_reservations(self):
        print("\nYour Reservations:")

        for item in self.__reservations:
            print(item)


# Creating object
t = TravelBooking()

# Searching flights
t.search_flights('Indore to Delhi')

# Searching hotels
t.search_hotels('Taj Hotel')

# Booking reservations
t.book_reservation('Indore to Delhi')
t.book_reservation('Taj Hotel')

# Display reservations
t.show_reservations()

# Cancelling reservation
t.cancel_reservation('Taj Hotel')

# Display updated reservations
t.show_reservations()