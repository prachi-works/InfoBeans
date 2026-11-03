# Movie Rating System
# Create a class Movie with fields: name, genre, and rating.
# Use setters and create a method isHit() that returns true if rating ≥ 8.0.

class Movie:
    def __init__(self,name,genre,rating):
        self.__name=name
        self.__genre=genre
        self.__rating=rating

    def set_name(self,name):
        self.__name=name

    def set_genre(self,genre):
        self.__genre=genre

    def set_rating(self,rating):
        self.__rating=rating

    def isHit(self):
        if self.__rating>=8.0:
            return True
        else:
            return False
m1=Movie('HanumanAnsh','bollywood',9)
m2=Movie('Student of the year','bollywood',7)
m3=Movie('IronMen','bollywood',8)

print(m1.isHit())
print(m2.isHit())
print(m3.isHit())