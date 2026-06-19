from abc import ABC, abstractmethod

class Person:
    def __init__(self, name, id_card, location, id, age, salary):
        super().__init__(id, name, age, salary)
        
        self.name = name
        self.id_card = id_card
        self.location = location

class Employee(ABC):
    def __init__(self, id, name, age, salary):
        self.id = id
        self.name = name
        self.age = age
        self.salary = salary
        
    def work(self):
        print(f"{self.name} đang làm việc")
        
    @abstractmethod
    def clock_in():
        pass
        
    def __add__(self, other):
        try:
            total_salary = self.salary + other.salary

        except TypeError:
            raise NotImplementedError("Lỗi không tương thích kiểu")
        
        return Employee(self.id, self.name, self.age, total_salary) 

# class IT(Person, Employee):
#     def __init__(self, id, name, id_card, location, age, salary):
#         super().__init__(name, id_card, location, id, age, salary)
        
#         self.deparment = "it"
        
class IT(Employee):
    def __init__(self, id, name, age, salary):
        super().__init__(id, name, age, salary)
        
        self.deparment = "it"
        
    def work(self):
        print(f"{self.name} đang sửa máy tính")
        
    def clock_in(self, hour, minute, second):
        return f"{hour}:{minute}:{second}"
    
    # it_1 + 2000000
    def __add__(self, other):
        self.salary += other
        
    def __gt__(self, other):
        return self.salary > other

class Sale(Employee):
    def __init__(self, id, name, age, salary):
        super().__init__(id, name, age, salary)
        
        self.deparment = "sales"
        
    def work(self):
        print(f"{self.name} đang tiếp thị sản phẩm")

    @staticmethod
    def clock_in():
        return "Không cần clock in"

class HR(Employee):
    def __init__(self, id, name, age, salary):
        super().__init__(id, name, age, salary)
        
        self.deparment = "hr"
        
    def work(self):
        print(f"{self.name} đang tuyển dụng nhân sự")
    
    def clock_in(self, hour, minute, second):
        return f"{hour}:{minute}:{second}"

class Machine:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def work(self):
        print(f"Máy {self.name} đang làm việc")

# it_1 = IT("IT01", "Nguyễn Văn A", "072211112222", "TP. HCM", 25, 5000000)

# print(it_1.id)
# print(it_1.name)
# print(it_1.age)
# print(it_1.salary)

# it_1.work()

# print(IT.mro())

it_1 = IT("IT01", "A",  25, 5000000)
sale_1 = Sale("S01", "B", 20, 4000000)
hr_1 = HR("HR01", "C", 30, 4500000)

# family_1 = it_1 + hr_1 # it_1.__add__(hr_1)

# print(family_1.salary)

# it_1 + 2000000 # it_1.__add__(2000000)
# print(it_1.salary)

# print(it_1 > 4500000)

# machine_1 = Machine("Máy gặt lúa", 20)

# it_1.work()
# sale_1.work()
# hr_1.work()
# machine_1.work()

print(it_1.clock_in(8, 30, 28))