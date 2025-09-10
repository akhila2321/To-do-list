# a = int(input("Enter the number"))
# b = int(input("Enter the number"))
# i =1
# while i <a:
#     print(str(i)+" "+b)
# n = int(input())
# i = 1
# j = 1
# while i<=n:
#     print("* "*i)
#     i = i+1
# while j<=n:
#     print("* "*i)
#     i = i+1

n = int(input())
for i in range(n):
    pin = input()
    sum = 0
    for j  in range(len(pin)):
        a = pin[j]
        sum += int(a)
if sum %4 == 0:
    print("Open")
else:
    print("Locked")

