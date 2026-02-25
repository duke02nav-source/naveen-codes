# print("Welcome to the Pizza Shop")

# # Category
# print("\nPizza Categories")
# print("1. Normal")
# print("2. Deluxe")
# category = int(input("Enter your Choice [1 or 2]: "))

# # Type
# print("\nPizza Types")
# print("1. Veg")
# print("2. Non Veg")
# pizza_type = int(input("Enter your Choice [1 or 2]: "))

# # Base price
# if category == 1 and pizza_type == 1:
#     base_price = 200
# elif category == 1 and pizza_type == 2:
#     base_price = 400
# elif category == 2 and pizza_type == 1:
#     base_price = 300
# elif category == 2 and pizza_type == 2:
#     base_price = 500
# else:
#     print("Invalid Choice")
#     exit()

# # Extras
# extra_cheese = 0
# extra_toppings = 0
# water_total = 0
# ketchup_total = 0
# soft_drink_total = 0
# takeaway_charge = 0

# # Cheese
# if input("\nEnter Cheese? [1.Yes or 2.No]: ") == "1":
#     extra_cheese = 100

# # Toppings
# if input("Enter Topping? [1.Yes or 2.No]: ") == "1":
#     extra_toppings = 100

# # Water
# if input("Do you want Water Bottles? [1.Yes or 2.No]: ") == "1":
#     bottles = int(input("How many bottles?: "))
#     water_total = bottles * 20

# # Ketchup
# if input("Do you want Ketchup? [1.Yes or 2.No]: ") == "1":
#     packets = int(input("How many Packets?: "))
#     ketchup_total = packets * 5

# # Soft Drinks
# if input("Do you want Soft Drinks? [1.Yes or 2.No]: ") == "1":
#     cans = int(input("How many Cans?: "))
#     soft_drink_total = cans * 75

# # Takeaway
# if input("Is it a Take Away? [1.Yes or 2.No]: ") == "1":
#     takeaway_charge = 20

# # Total calculation
# total_cost = (base_price + extra_cheese + extra_toppings +
#               water_total + ketchup_total +
#               soft_drink_total + takeaway_charge)

# gst = total_cost * 0.18
# net_amount = total_cost + gst

# # Bill Format Like Photo
# print("\n--------------------------------")
# print("** Pizza Bill Generator **")
# print("--------------------------------")
# print("Base Price           =", base_price)
# print("Extra Cheese         =", extra_cheese)
# print("Extra Toppings       =", extra_toppings)
# print("Water Bottle         =", water_total)
# print("Ketchup Packets      =", ketchup_total)
# print("Soft Drinks          =", soft_drink_total)
# print("Take Away Charges    =", takeaway_charge)
# print("--------------------------------")
# print("Total Cost           =", total_cost)
# print("GST Charges (18%)    =", round(gst, 2))
# print("--------------------------------")
# print("Net Amount Payable   =", round(net_amount, 2))

#srack-LIFO OR FILO
#operations
#1)push--> insert
#2)pop--> delete
#3)peek--> top element

#isEmpty-check stack empty
#SIZE-number of items

#PUSH-add an item at top
#1)create empty stack
#2)input value
#3)add value to stack
#4)print stack

#pseudocode
# push(data)
# if(stack is full)
#     print("Stack overflow")
# else
#     top=top+1
#     stack[top]=data

#pop(data)
# if(stack is empty)
#     print("Stack underflow")
# else
#     data=stack[top]
#     top=top-1
#     return data

# stack = []

# while True:
#     print("1.Push 2.Pop 3.Peek 4.Display 5.Exit")
#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         value = int(input("Enter data to push: "))
#         stack.append(value)
#         print("Pushed:", value)

#     elif choice == 2:
#         if not stack:
#             print("Stack empty")
#         else:
#             value = stack.pop()
#             print("Popped value:", value)

#     elif choice == 3:
#         if not stack:
#             print("Stack empty")
#         else:
#             print("Top element:", stack[-1])

#     elif choice == 4:
#         print("Stack:", stack)

#     elif choice == 5:
#         print("Exiting...")
#         break

#     else:
#         print("Invalid choice")
    

# queue operations
# 1)enqueue--> insert an item at rear
# 2)dequeue--> delete an item from front

# queue = []

# while True:
#     print("1.Enqueue 2.Dequeue 3.Display 4.Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         value = int(input("Enter data to enqueue: "))
#         queue.append(value)
#         print("Enqueued:", value)

#     elif choice == 2:
#         if not queue:
#             print("Queue empty")
#         else:
#             value = queue.pop(0)
#             print("Dequeued value:", value)

#     elif choice == 3:
#         print("Queue:", queue)

#     elif choice == 4:
#         print("Exiting...")
#         break

#     else:
#         print("Invalid choice") 

#circular queue
#1)reuse empty space
#save memory

#if front is free,rear can reuse it

# n=3
# queue=[None]*3
# front=0
# rear=0

# #insert
# queue[rear]=10
# rear=(rear+1)%size

#      [10----]
# [10,20,---]
# [10,20,30,---]
# delete->10

# [-20 30 - -]

# import conditions
# queue is full when rear + 1 % size == front

# queue is empty when front ==-1

# circular movements
# rear=(rear+1)%size
# front=(front+1)%size
#             |
        
# size = 5
# queue = [None] * size
# front = -1
# rear = -1

# def enqueue(value):
#     global front, rear
    
#     if (rear + 1) % size == front:
#         print("Queue Full")
#         return
    
#     if front == -1:
#         front = 0
    
#     rear = (rear + 1) % size
#     queue[rear] = value
#     print(value, "inserted")

# def dequeue():
#     global front, rear
    
#     if front == -1:
#         print("Queue Empty")
#         return
    
#     removed = queue[front]
    
#     if front == rear:
#         front = rear = -1
#     else:
#         front = (front + 1) % size
    
#     print(removed, "removed")

# def display():
#     if front == -1:
#         print("Queue Empty")
#         return
    
#     i = front
#     print("Queue elements:")
    
#     while True:
#         print(queue[i], end=" ")
#         if i == rear:
#             break
#         i = (i + 1) % size
#     print()

# while True:
#     print("\n1.Enqueue")
#     print("2.Dequeue")
#     print("3.Display")
#     print("4.Exit")

#     choice = int(input("Enter choice: "))

#     if choice == 1:
#         value = int(input("Enter value: "))
#         enqueue(value)

#     elif choice == 2:
#         dequeue()

#     elif choice == 3:
#         display()

#     elif choice == 4:
#         break

#     else:
#         print("Invalid choice")





    
