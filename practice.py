from abc import ABC,abstractmethod

class PaymentProcessor(ABC):
  @abstractmethod
  def pay(self,amount):
    pass
  
class Upi(PaymentProcessor):
  def pay(self,amount):
      self.amount=amount
      print("amount is pay by upi : ", amount)
  
class Card(PaymentProcessor):
  def pay(self,amount):
      self.amout=amount
      print("amount is pay by card",amount)
  
upi=payByUpi()
card=payBycards()
  
upi.pay(3000)
card.pay(500)


# 1
from abc import ABC,abstractmethod

class PaymentProcessor(ABC):
  @abstractmethod
  def pay(self,amount):
    pass
  
class Upi(PaymentProcessor):
  def pay(self,amount):
      self.amount=amount
      print("amount is pay by upi : ", amount)
  
class Card(PaymentProcessor):
  def pay(self,amount):
      self.amout=amount
      print("amount is pay by card",amount)
  
paybyCard=Card()
paybyUpi=Upi()
  
paybyCard.pay(80)
paybyUpi.pay(100)
