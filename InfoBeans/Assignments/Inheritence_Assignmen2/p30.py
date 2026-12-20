from abc import ABC, abstractmethod


class Chatbot(ABC):

    def __init__(self, user_name):
        self.user_name = user_name
        self.history = []

    @abstractmethod
    def reply(self, message):
        pass

    def save_history(self, message, response):
        self.history.append((message, response))

    def display_history(self):
        print("\n--- Chat History ---")

        if not self.history:
            print("No conversation yet.")
        else:
            for message, response in self.history:
                print("You:", message)
                print("Bot:", response)


class SupportBot(Chatbot):

    def reply(self, message):

        message = message.lower()

        if "order" in message:
            response = "Please provide your order ID to check the status."

        elif "refund" in message:
            response = "Your refund request will be processed within 5-7 days."

        elif "complaint" in message:
            response = "We apologize for the inconvenience. Your complaint has been registered."

        else:
            response = "Sorry, I couldn't understand your issue."

        self.save_history(message, response)
        return response


class SalesBot(Chatbot):

    def reply(self, message):

        message = message.lower()

        if "laptop" in message:
            response = "We have laptops starting from Rs. 35,000."

        elif "mobile" in message:
            response = "We have smartphones starting from Rs. 10,000."

        elif "discount" in message:
            response = "We are offering a 10% discount on selected products."

        else:
            response = "Please tell me which product you want to purchase."

        self.save_history(message, response)
        return response


class FAQBot(Chatbot):

    def reply(self, message):

        message = message.lower()

        if "timing" in message or "hours" in message:
            response = "Our working hours are 9 AM to 6 PM."

        elif "location" in message or "address" in message:
            response = "Our office is located in Indore."

        elif "contact" in message:
            response = "You can contact us through support@example.com."

        else:
            response = "Sorry, this question is not available in our FAQ."

        self.save_history(message, response)
        return response


# Main program

print("Welcome to Chatbot System")

name = input("Enter your name: ")

print("\nChoose Chatbot:")
print("1. Support Bot")
print("2. Sales Bot")
print("3. FAQ Bot")

choice = int(input("Enter your choice: "))

if choice == 1:
    bot = SupportBot(name)

elif choice == 2:
    bot = SalesBot(name)

elif choice == 3:
    bot = FAQBot(name)

else:
    print("Invalid choice")
    exit()


while True:

    message = input("\nYou: ")

    if message.lower() == "exit":
        print("Goodbye", name)
        break

    response = bot.reply(message)

    print("Bot:", response)


    option = input("View chat history? (yes/no): ")

    if option.lower() == "yes":
        bot.display_history()