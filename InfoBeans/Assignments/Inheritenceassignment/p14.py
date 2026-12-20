# 14. Multiple Inheritance Example

# Classes:

# Father
# Mother
# Child(Father, Mother)


class Father:
    def __init__(self, father_skill):
        self.__father_skill = father_skill

    def show_father_skill(self):
        print("Father's skill:", self.__father_skill)


class Mother:
    def __init__(self, mother_skill):
        self.__mother_skill = mother_skill

    def show_mother_skill(self):
        print("Mother's skill:", self.__mother_skill)


class Child(Father, Mother):
    def __init__(self, name, father_skill, mother_skill):
        Father.__init__(self, father_skill)
        Mother.__init__(self, mother_skill)
        self.__name = name

    def display(self):
        print("Child:", self.__name)
        self.show_father_skill()
        self.show_mother_skill()


child = Child("Aarav", "Problem solving", "Painting")
child.display()