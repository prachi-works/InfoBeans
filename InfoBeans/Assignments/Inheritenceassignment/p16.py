# Q16. E-commerce User Roles
# Question: Create User, Seller(User), and PremiumSeller(Seller). Add premium benefits.

class User:
    def __init__(self, username, email):
        self.__username = username
        self.__email = email

    def get_username(self):
        return self.__username

    def display_profile(self):
        print("Username:", self.__username)
        print("Email:", self.__email)


class Seller(User):
    def list_product(self, product):
        print(self.get_username(), "listed", product)


class PremiumSeller(Seller):
    def show_benefits(self):
        print("Priority support")
        print("Reduced selling fees")


seller = PremiumSeller("prachi", "prachi@example.com")
seller.display_profile()
seller.list_product("Laptop")
seller.show_benefits()