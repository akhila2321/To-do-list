# n = int(input())
# factorial = 1
# i =1
# if n <0:
#     print("actorial doesnot exist for negative numbers.")
# elif n == 0:
#     print("facrorial of 0 is 1")
# else:
#     for i in range(1,n+1):
#         factorial *= i
#         # i += 1
#     print("Factorial of", n ,"is", factorial)

# #using recursion
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n-1)
# num = int(input())
# result = factorial(n = num)
# print(result)
# using for loop
# n = int(input("Enter number of terms: "))
# a = 0
# b = 1

# print("Fibonacci Series:", end=" ")
# for i in range(n):
#     print(a, end=" ")
#     c = a + b
#     a = b
#     b = c
# # using while loop
n = int(input())
a = 0
b = 1
count = 0
print("Fibinocci Series", end = " ")
while count < n:
    print(a,end=" ")
    c = a+b
    a = b 
    b = c
    count += 1 
#using recursion
def fibinocci(n):
    if n == 0 or n == 1:
        return n 
    return fibinocci(n-1) + fibinocci(n-2)
num = int(input())
result = fibinocci( n = num)
print(result)
