from abc import ABC, abstractmethod

class Chatbot(ABC):

    @abstractmethod
    def reply(self):
        pass


class SupportBot(Chatbot):

    def reply(self):
        print("Hello! How can I help you with your problem?")


class SalesBot(Chatbot):

    def reply(self):
        print("Welcome! Are you interested in purchasing our products?")


# Creating objects
support = SupportBot()
sales = SalesBot()

support.reply()
sales.reply()