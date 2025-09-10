#max of 2 num
a=2
b=3
print(max(a,b))

#using conditional statements
a=4
b=6
if a<b:
    print(a)
else:
    print(b)

#ternary operator

a=7
b=6
res = a if a > b else b
print(res)

# 3) Factorial of a number
num = 6 
factorial = 1
for i in range(1,num+1):
    factorial *=i
print(f"The facrtorial of {num} is {factorial}")

# using recursive method # Ternary operator
def factorial(n):
    return 1 if (n==1 or n==0) else n * factorial(n-1)
num = 5
print("Factorial of",num,"is",factorial(num))

#using Math
import math
def factorial(n):
    return(math.factorial(n))
num = 6
print("Factorial of",num,"is",factorial(num))


#using numpy
import numpy
n=7
x=numpy.prod([i for i in range(1,n+1)])
print( f"The Factorial of number is {x}")


# Function to find prime factors of a number
def primefactors(n):
    factors = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            if i not in factors:
                factors[i] = 0
            factors[i] += 1
            n //= i
        i += 1
    if n > 1:
        if n not in factors:
            factors[n] = 0
        factors[n] += 1
    return factors
# Function to find factorial of a number
def factorial(n):
    result = 1
    for i in range(2, n+1):
        factors = primeFactors(i)
        for p in factors:
            result *= p ** factors[p]
    return result


#4) Simple intrest

def simple_intrest(p,t,r):
    print("The principal is",p)
    print("The time perios is",t)
    print("The rate of intrest is",r)
    si=(p*t*r)/100
    print("The simple intrest is",si)
    return si
simple_intrest(8,6,9)


#taking input from user
def simple_intrest(p,t,r):
    print("The principal is",p)
    print("The time perios is",t)
    print("The rate of intrest is",r)
    si=(p*t*r)/100
    print("The simple intrest is",si)
P = int(input("enter the principal amount:"))
T = int(input("enter the time period:"))
R = int(input("enter the rate of intrest:"))
simple_intrest(P,T,R)

#5) Compound intrest
def compound_intrest(principal,rate,time):
    Amount = principal * (pow((1+rate/100),time))
    CI = Amount - principal
    print("Compound intrest is",CI)

compound_intrest(100000,10.5,5)

# Intrest with user input

def compound_intrest(principal,rate,time):
    Amount = principal * (pow((1+rate/100),time))
    CI = Amount - principal
    print("Compound intrest is",CI)

principal = int(input("Enter the principal amount: "))
rate = int(input("Enter rate of interest: "))
time = int(input("Enter time in years: " ))
#Function Call
compound_intrest(principal,rate,time)
 
def power(x,y):
    if y == 0:
        return 1
    if y % 2 == 0:
        return power (x,y//2)* power (x,y//2)
    return x* power(x,y//2)*power(x,y//2)
def order (x):
    n = 0
    while (x!=0):
        n = n+1
        x = x // 10
    return n

def isArmstrong(x):
    n = order(x)
    temp = x
    sum1 = 0

    while (temp != 0):
        r = temp % 10
        sum1 = sum1 + power(r,n)
        temp = temp // 10
    return (sum1 == x)

x = 153
print(isArmstrong(x))
x = 1253
print(isArmstrong(x))


#ascii value of a character
c ='B'
print("The ASCII value of  c is",ord(c))

char_c='B'
ascii_a=ord('B')
print(ascii_a)
#gettingvalue
a=65
ascii_a=chr(a)
print(ascii_a)


#sum o squares of first n natuaral numbers
def squaresum(n):
    sm = 0
    for i in range(1,n+1):
        sm = sm + (i*i)
    return sm

n = 4
print(squaresum(n))


#another method

def squaresum(n):
    return (n*(n+1) * (2*n+1)) // 6

n =4
print(squaresum(n))

#cube sum of first natural numbers
def sumofcube(n):
    sum = 0
    for i in range(1,n+1):
        sum +=i* i*i
    return sum
n = 5
print(sumofcube(n))


#Another method

def sumofcube(n):
    x=0
    if n%2 == 0:
        x = (n/2) * (n+1)
    else:
        x = ((n+1)/2)*n

    return (int)(x*x)
n=5
print(sumofcube(n))
