# 18. Write a Java program to create a class called "Restaurant" with attributes for menu items, prices, and ratings, and methods to add and remove items, and to calculate average rating.
class Restaurant:

    def __init__(self,menu_itmes,prices,ratings):
        self.__menu_items=menu_itmes
        self.__prices=prices
        self.__ratings=ratings

    def add_items(self,items):
        self.__menu_items.append(items)
        print('Added item successfully!!')

    def remove_items(self,items):
        if items in self.__menu_items:
            self.__menu_items.remove(items)
            print('item removed successfuly!!')
        else:
            print('item not found')

    def calculate_avg(self):
        if len(self.__ratings)==0:
            return 0
        return sum(self.__ratings)/len(self.__ratings)
r1=Restaurant(
   ['Pizza','Burger','Pasta'],
   [200,100,150],
   [4,5,3,5,4]
   )
#adding item
r1.add_items('sandwich')

r1.remove_items('Burger')

print('Avg. Rating is :',r1.calculate_avg())