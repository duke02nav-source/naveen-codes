#string palindrome
# a=input("enter a string: ")
# if a==a[::-1]:
#      print("the string is a palindrome.")
# else:
#     print("the string is not a palindrome.")
    
    
#move zeros
# nums=[0,1,0,3,12]
# non_zero_index=0
# for i in range(len(nums)):
#     if nums[i]!=0:
#         nums[non_zero_index]=nums[i]
#         non_zero_index+=1
#         print(nums)

#single number
# def single_number(nums):
#      result = 0
#      for num in nums:
#          result ^= num
#      return result
# print(single_number([1,1,2,3,4,5,6,7,8,9,0]))

#roman to integer
# def roman_to_int(s):
#     roman_values = { 'I': 1, 'V': 5, 'X': 10, 'L': 50,'C': 100, 'D': 500, 'M': 1000}
#     total = 0
#     prev_value = 0
#     for char in reversed(s):
#         value = roman_values[char]
#         if value < prev_value:
#             total -= value
#         else:
#             total += value
#         prev_value = value
#     return total
# print(roman_to_int("MCMXCIV"))

#maximum product of three numbers
# def maximum_product(nums):
#     nums.sort()
#     return max(nums[0] * nums[1] * nums[-1], nums[-1] * nums[-2] * nums[-3])
# print(maximum_product([-10, -10, 5, 2]))