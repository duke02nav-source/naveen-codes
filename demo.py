# datatype
# int
# float
# str
# bool

# birthyear=2006
# futureyear=2026
# print(futureyear-birthyear)
# birth=int(input("enter the year"))
# print("age:",2026-birth)

# current_age=20
# estimated_age=60
# perday=10
# rest_years=estimated_age-current_age
# total_amount=perday*rest_years
# # print("total_spent=",total_amount)

# current_age=20
# maximum_age=70
# per_day=6
# rest_year=maximum_age-current_age
# convert_days=rest_year*365
# total_con=per_day*convert_days
# print(total_con)

# total_dist=450
# mileage=30
# price_per_liter=100
# total=total_dist/mileage
# total_cost=total*price_per_liter
# print(total_cost)

# gb=2
# days=30
# total=gb*days
# print(total)

# original_price=1000
# discount_percent=20
# discount_price=original_price*discount_percent/100
# total=original_price-discount_price
# print(total)

# x=int(input("enter the value of x: "))
# y=int(input("enter the value of y: "))
# if x==y:
#     print("x is equal to y")
# elif x>y:
#     print("x greater than y")
# else :
#     print("x less than y")

# string=input("enter the string: ")
# if string.() in "aeio":
#     print("vowel")
# elif char.isolpha():
#     print("the charecter is constant")
# else:
#     print("the charecter is not a vowel or constant")

# mark=60
# if mark==100:
#      print("S grade")
# elif mark>=90:
#     print("A grade")
# elif mark>=80:
#     print("B grade")
# elif mark>=70:
#     print("C grade")
# elif mark>=60:
#     print("D grade")
# elif mark>=50:
#     print("E grade")
# else:
#     print("F grade")
    
# x=int(input("enter the price of banana: "))
# y=int(input("enter the cost of bananas sold: "))
# total=y*12
# total_revenue=(12*y)-x
# if total_revenue<x:
#     print("the profit is $",total_revenue)
# elif total==0:
#     print("there is no profit and no loss")
# else:
#     print("the loss is $",total_revenue)

# acount_balance=float(input("enter the account balance"))
# account_pin=int(input())
# if account_pin == 1234:
#     print("Pin is correct. You can proceed with your transaction.")
#     withdraw_amount = float(input("Enter the amount to withdraw: "))
#     if withdraw_amount == 0:
#         print("Invalid amount. Please enter a positive number.")
#     elif withdraw_amount > account_balance:
#         print("Insufficient balance.")
#     elif account_balance>withdraw_amount:
#         new_balance = account_balance-withdraw_amount
#         print("Withdrawal successful.")
#         print("Remaining balance:",new_balance)
#     else:
#         print("Wrong pin. Access denied.")

# sum=0
# for i in range(1,100):
#     print(i)
#     sum=i+sum
# print(sum)

# sum=0
# for i in range(1,100):
#     if i%2==0:
#         sum=sum+i
#     print("the total of even number is",sum)

# for i in range(1,11):
#     sum=i*5
#     print(i,"* 5=",sum)

# a=5
# for i in range (1,a+1):
#     print("*"*i)

# n=5
# for i in range(n+0,0,-1):
#     print("*"*i)

#while loop
# sum=0
# i = 1
# while i < 100:
#       print(i)
#       sum =sum+i 
#    i = i+ 2
# print("total odd number: ",sum)

# sum=0
# i =2
# while i <= 100:
#     if i % 2 == 0:
#        print(i)
#        sum =sum +i
#     i = i+2
# print("total even number: ",sum)

# i=1
# while i <= 10:
#     sum = i * 5
#     print(i,"*5=",sum)
#     i +=1

# numbers = [1,2,3,4,50]
# total = 0
# i=0
# while i < len(numbers):
#     total += numbers[i]
#     i += 1
#     print("average:", total / len(numbers))

# total_seats = 50
# seat_number = 1
# while seat_number <= total_seats:
#     name = input("enter pasengers name: ")
#     print("seat",seat_number,"booked for", name)
#     seat_number += 1
# print("all seats are booked")

# n=int(input("enter the number terms: "))
# t1 = 0
# t2 = 1
# for i in range(n):
#  print(t1)
#  t3 = t1 + t2 
#  t1 = t2
#  t2 = t3
    

# #list
# a=[1,2,3,4,5]
# b=["apple,orange,banana"]
# e=[1,7,3,9,5]
# #list indexing
# print(a[1])
# print(b[0])
# #list slicing
# print(a[1:4])
# #list concatenation
# c=a+b
# print(c)
# #repearing list
# d=a*3
# print(d)
# #list length
# print(len(a))
# #list membership
# print(3 in a)
# print("grape in b")
# #list method
# a.reverse()
# print(a)
# b=a.copy()
# print(a)
# a.append(6)
# print(a)
# a.insert(0,0)
# print(a)
# a.remove(3)
# print(a)
# a.extend(e)
# print(a)
# a.pop(1)
# print(a)
# a.clear()
# print(a)
# e.index(5)
# print(a)
# a.sort()
# print(a)
# print(e.index(3))
# print(e.count(3))
# #list comprehension
# print(a==e)
# print(a>e)
# squares=[x**2 for x in a]
# print(squares)


#lambda function
# num=(1,2,3,4,5)
# def fun(x):
#     return x*2
# result=list(map(fun,num))
# print(result)
# f=list(filter(lambda x: x%2==0,num))
# print(f)

# reduce
# from functools import reduce
# num=[1,2,3,4,5,6,7,8,9,10]
# # result=reduce(lambda x,y: x+y,num)
# # print(result)
# e=list(filter(lambda x: x%2==0,num))
# print("e =",e)
# sum=reduce(lambda x,y: x+y,e)
# print(sum)
# o=list(filter(lambda x: x%2==1,num))
# print("0 =",0)
# sum=reduce(lambda x,y: x+y,o)
# print(sum)

# #palindrome
# a=input("enter a string: ")
# if a==a[::-1]:
#      print("the string is a palindrome.")
# else:
#     print("the string is not a palindrome.")

#without slicing
# word=input("enter a word")
# rev=" "
# for ch in word:
#     rev=ch+rev
#     if word==rev:
#         print("palindrome")
#     else:
#         print("not a palaindrome")



