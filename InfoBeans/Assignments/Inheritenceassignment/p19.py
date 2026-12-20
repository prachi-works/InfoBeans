# Q19. Mobile Phone Hierarchy
# Question: Create Phone, Smartphone(Phone), and AndroidPhone(Smartphone). Add Android features.
class Phone:
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model

    def call(self, number):
        print("Calling", number, "from", self.__model)

    def get_brand(self):
        return self.__brand


class Smartphone(Phone):
    def browse_internet(self):
        print("Browsing the internet")


class AndroidPhone(Smartphone):
    def install_app(self, app):
        print("Installing Android app:", app)


phone = AndroidPhone("Samsung", "Galaxy")

phone.call("9876543210")
phone.browse_internet()
phone.install_app("Google Maps")