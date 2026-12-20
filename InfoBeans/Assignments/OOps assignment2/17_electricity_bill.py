class Consumer:
    RATE_PER_UNIT = 6.5

    def __init__(self, consumer_id, units_consumed):
        if units_consumed < 0:
            raise ValueError("Units cannot be negative")
        self.consumer_id = consumer_id
        self.units_consumed = units_consumed

    def calculate_bill(self):
        return self.units_consumed * self.RATE_PER_UNIT

    @staticmethod
    def calculate_surcharge(amount, surcharge_rate):
        return amount * surcharge_rate / 100

    def display_bill(self):
        amount = self.calculate_bill()
        surcharge = self.calculate_surcharge(amount, 5)
        print("Consumer ID:", self.consumer_id)
        print("Units consumed:", self.units_consumed)
        print("Base bill:", amount)
        print("Surcharge:", surcharge)
        print("Total bill:", amount + surcharge)


if __name__ == "__main__":
    consumer = Consumer("C101", 250)
    consumer.display_bill()
