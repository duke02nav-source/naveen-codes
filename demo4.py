# s1=input("Enter first word: ")
# s2=input("Enter second word: ")

# if sorted(s1)==sorted(s2):
#     print("Anagrams")
# else:    
#     print("Not Anagrams")  

#climbing stairs
# n=int(input("enter number of step"))

# if n==1:
#     print(1)
# elif n == 2:
#     print(2)
# else:
#     a=1
#     b=2
#     for i in range(3,n+1)
#         c=a+b
#         a=b
#         b=c
#     print(b)

#fizzbuzzi
# n=int(input("Enter a number: "))
# for i in range(1,n+1):
#     if i%3==0 and i%5==0:
#         print("FizzBuzz")
#     elif i%3==0:
#         print("Fizz")
#     elif i%5==0:
#         print("Buzz")
#     else:
#         print(i)
    

#integer of two arrays
# def intersection(nums1, nums2):
#     return list(set(nums1) & set(nums2))

# nums1 = [1, 2, 2, 1]
# nums2 = [2, 2]

# print(intersection(nums1, nums2))

#merge two sorted list
# l1=[1,2,3]
# l2=[2,5,6]
# lisorted=sorted(l1)
# lisorted=sorted(l2)
# m=l1+l2
# print(m)

# #add digit
# num=int(input("enter a number":))
# if num ==:
#     print(0)
# else:
#     print(1+(num-1)%9)
        
# def containDuplicate(nums):
#     seen = set()
    
#     for num in nums:
#         if num in seen:
#             return True
#         seen.add(num)
    
#     return False
# print(containDuplicate([1,1,2,3,4,5,6,7,8,9,0]))

# import math 
# x=25
# print(math.sqrt(x))
# result=math.sqrt(x)
# print(result)

#single number
# def single_number(nums):
#     result=0
#     for num in nums:
#         result ^= num
#     return result

# #power of 4
# n=int(input("enter a number: "))
# while n%4==0 and n!=0:
#     n=n//4 
#     print(n==1)

#power of 2
# n=int(input("enter a number: "))
# while n%2==0 and n!=0:
#     n=n//2 
#     print(n==1)

# #power of 3
# n=int(input("enter a number: "))
# while n%3==0 and n!=0:  
#     n=n//3 
#     print(n==1) 

#best time to buy and sell stock
# prices = [7,1,5,3,6,4]
# max_profit=0
# buy_day=0
# sell_day=0
# for i in range(len(prices)):
#     for j in range(i+1,len(prices)):
#         profit=prices[j]-prices[i]
#         if profit>max_profit:
#             max_profit=profit
#             buy_day=i
#             sell_day=j
# print("max profit:",max_profit)
# print("buy day:",buy_day)   
# print("sell day:",sell_day)

# #oops
# def func(a,b)
#     return a+b
# result=func(2,3)
# print(result)

#00ps
# class student:
#     def details(self,name,mark):
        
#         if mark>=60:
#             result="pass"
#             print(result)
#         else:
#             result="fail"
# s1=student()
# s2=student()
# s1.details("john",70)                                    
# s2.details("jane",45)

#syntax
# class classname:
#     def methodname(self): 
#         print("message")    


#with constructor
# class student:
#     def __init__(self,name,mark):
#         self.name=name
#         self.mark=mark
#     def methodname(self):
#         if self.mark>=60:
#             result="pass"
#             print(result)
#         else:
#             result="fail"
#         print("student name:",self.name)
#         print()
#         print()
# name=input("enter student name: ")
# mark=int(input("enter student mark: "))
# s1=student(name,mark)
# s1.methodname()

#celcius to fahrenheit
# array=[10,20,30,40,50]
# for c in array:
#     f=(c*9/5)+32
#     print(f"{c} degrees Celsius is equal to {f} degrees Fahrenheit.")

#BANK ACCOUNT
# class BankAccount:
#     def __init__(self, name, pin, balance=0):
#         self.name = name
#         self.__pin = pin
#         self.__balance = balance

#     def deposit(self, amt):
#         self.__balance += amt
#         print("Deposited!")

#     def withdraw(self, amt, pin):
#         if pin != self.__pin:
#             print("Invalid PIN!")
#         elif amt > self.__balance:
#             print("Insufficient Balance!")
#         else:
#             self.__balance -= amt
#             print("Withdrawn!")

#     def balance(self, pin):
#         if pin == self.__pin:
#             print("Balance:", self.__balance)
#         else:
#             print("Wrong PIN!")


# Create Account
# name = input("Name: ")
# pin = input("Set PIN: ")
# acc = BankAccount(name, pin)

# while True:
#     print("\n1.Deposit  2.Withdraw  3.Balance  4.Exit")
#     ch = input("Choose: ")

#     if ch == "1,Deposit":
#         acc.deposit(float(input("Amount: ")))
#     elif ch == "2,Withdraw":
#         acc.withdraw(float(input("Amount: ")), input("PIN: "))
#     elif ch == "3,Balance":
#         acc.balance(input("PIN: "))
#     elif ch == "4,Exit":
#         break
    
# POLYMORPHISM

# print(len("hello"))              
# print(len([1,2,3,4,5]))          

# print(5 + 3)                   
# print("5" + "3")               

# def add(a, b):
#     return a + b

# print(add(5, 3))                
# print(add("5", "3"))            

# class animal:
#     def speak(self):
#         return "Animal speaks"
# class dog(animal):
#     def speak(self):
#         return "Woof!"
# class cat(animal):
#     def speak(self):
#         return "Meow!"
# animals = [dog(), cat()]
# for a in animals:
#     print(a.speak())
    
    
    
    

#abstaction
