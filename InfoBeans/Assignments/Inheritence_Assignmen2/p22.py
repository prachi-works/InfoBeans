# 22. Notification Service
# Problem Statement

# Application sends notifications differently.

# Create:

# abstract class Notification

# Child:

# EmailNotification
# SMSNotification
# PushNotification
from abc import ABC, abstractmethod

class Notification(ABC):

    def __init__(self, message):
        self.message = message

    @abstractmethod
    def send_notification(self):
        pass


class EmailNotification(Notification):

    def send_notification(self):
        print("Sending Email Notification:", self.message)


class SMSNotification(Notification):

    def send_notification(self):
        print("Sending SMS Notification:", self.message)


class PushNotification(Notification):

    def send_notification(self):
        print("Sending Push Notification:", self.message)


# Creating objects

n1 = EmailNotification("Your order has been confirmed")
n2 = SMSNotification("Your OTP is 123456")
n3 = PushNotification("You have a new message")

n1.send_notification()
n2.send_notification()
n3.send_notification()