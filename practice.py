# from abc import ABC,abstractmethod

# class PaymentProcessor(ABC):
#   @abstractmethod
#   def pay(self,amount):
#     pass
  
# class Upi(PaymentProcessor):
#   def pay(self,amount):
#       self.amount=amount
#       print("amount is pay by upi : ", amount)
  
# class Card(PaymentProcessor):
#   def pay(self,amount):
#       self.amout=amount
#       print("amount is pay by card",amount)
  
# payByUpi=Upi()
# payBycards=Card()
  
# payByUpi.pay(3000)
# payBycards.pay(500)


# # # 1
# from abc import ABC,abstractmethod

# class PaymentProcessor(ABC):
#   @abstractmethod
#   def pay(self,amount):
#     pass
  
# class Upi(PaymentProcessor):
#   def pay(self,amount):
#       self.amount=amount
#       print("amount is pay by upi : ", amount)
  
# class Card(PaymentProcessor):
#   def pay(self,amount):
#       self.amout=amount
#       print("amount is pay by card",amount)
      
# class Checkout:
#     def __init__(self, processor: PaymentProcessor):  # depends on abstraction
#         self.processor = processor

#     def pay(self, amount):
#         self.processor.pay(amount)

# # Swap freely — Checkout never changes
# Checkout(Card()).pay(80)
# Checkout(Upi()).pay(100)   
  
# paybyCard=Card()
# paybyUpi=Upi()
  
# paybyCard.pay(80)
# paybyUpi.pay(100)


# numbers = [1, 2, 3, 4, 5, 6]

# even_squares=[]
# for n in numbers:
#   if n % 2 == 0:
#     even_squares.append(n**2)
# print(even_squares)

#   difference between args and kwargs

# def student_details(*student_name, **student_details):
#     print("Positional arguments:", student_name)
#     print("Keyword arguments:", student_details)
# RollNO1=student_details("John", "Doe", age=20, grade="A")



#  
class Computer:
  def configuration(self):
    print("M4 , 13 inch , 16Gb ram ")
    
com1=Computer()
Computer.configuration(com1)

