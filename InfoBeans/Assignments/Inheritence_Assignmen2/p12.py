# 12. Authentication System
# Problem Statement

# Users can login using multiple methods.

# Create:

# abstract class Authentication

# Child:

# OTPAuth
# GoogleAuth
# FingerprintAuth
from abc import ABC, abstractmethod


class Authentication(ABC):

    @abstractmethod
    def login(self):
        pass


class OTPAuth(Authentication):

    def login(self):
        print("Login successful using OTP")


class GoogleAuth(Authentication):

    def login(self):
        print("Login successful using Google")


class FingerprintAuth(Authentication):

    def login(self):
        print("Login successful using Fingerprint")


auth_methods = [OTPAuth(), GoogleAuth(), FingerprintAuth()]

for auth in auth_methods:
    auth.login()