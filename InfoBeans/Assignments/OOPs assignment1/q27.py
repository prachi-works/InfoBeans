# 17. Write a Java program to create a class called "Movie" with attributes for title, director, actors, and reviews, and methods for adding and retrieving reviews.

class Movie:
    def __init__(self,title,director,actors,reviews):
        self.__title=title
        self.__director=director
        self.__actors=actors
        self.__reviews=reviews

    def add_reviews(self,review):
        self.__reviews.append(review)
        print('Review added successfuly')

    def retrieve_reviews(self):
        print('Reviews:')
        for review in self.__reviews:
            print(review)

m1=Movie('3 idiots','Rajkumari Hirani',
            ["Aamir Khan", "R. Madhavan", "Sharman Joshi"],
           ["Excellent movie", "Very inspiring"])


# Adding reviews
m1.add_reviews("Amazing story!")
m1.add_reviews("Great acting and direction.")

# Retrieving reviews
m1.retrieve_reviews()