
#Exercise 1: The Person Class (Attributes, Properties & __str__)

#Create a class called Person with name, age, and gender attributes. Implement getters and setters (using @property), an __init__() constructor, and a __str__() method so that p1 = Person('Michael', 45, 'M') and print(p1) work cleanly.
class Person:
    def __init__(self, name, age, gender):
        self._name = name
        self._age = age
        self._gender = gender

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        self._age = value

    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, value):
        self._gender = value

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}"

# Main program
p1 = Person('Michael', 45, 'M')
print(p1)


#Exercise 2: The Family Class (Composition, *args & add())

#Create a Family class composed of two required parent Person objects followed by a variable number of child Person arguments (*children). Include an add(child) method to append a new child and a __str__() method to display the whole family.

class Family:
    def __init__(self, parent1, parent2, *children):
        self.parent1 = parent1
        self.parent2 = parent2
        self.children = list(children)

    def add(self, child):
        self.children.append(child)

    def __str__(self):
        family_str = f"Parents: {self.parent1}, {self.parent2}\n"
        family_str += "Children:\n"
        for child in self.children:
            family_str += f"  - {child}\n"
        return family_str.strip()

# Main program
parent1 = Person('Alice', 40, 'F')
parent2 = Person('Bob', 42, 'M')
child1 = Person('Charlie', 10, 'M')
family = Family(parent1, parent2, child1)
print(family)



#Exercise 3: Comparing Families (<, ==, > Operator Overloading)

#Implement the special comparison methods (__lt__, __eq__, __gt__) in the Family class so two Family objects can be compared using <, ==, and > based on their number of children.








#Exercise 4: Employee Hierarchy (Inheritance & Polymorphism)

#Create a Worker base class with name, salary, and years_worked, a name() method, and a pension() method returning years_worked * 10% of salary. Derive Manager (20% pension) from Worker, and Executive (30% pension) from Manager.

class Worker:
    def __init__(self, name, salary, years_worked):
        self.name = name
        self.salary = salary
        self.years_worked = years_worked

    def pension(self):
        return self.years_worked * 0.10 * self.salary

class Manager(Worker):
    def pension(self):
        return self.years_worked * 0.20 * self.salary

class Executive(Manager):
    def pension(self):
        return self.years_worked * 0.30 * self.salary


# Main program
worker = Worker('John', 50000, 5)
manager = Manager('Jane', 70000, 5)
executive = Executive('Jim', 100000, 5)

print(f"Worker pension: {worker.pension()}")
print(f"Manager pension: {manager.pension()}")
print(f"Executive pension: {executive.pension()}")
