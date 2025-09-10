# num = int(input())
# n1 = str(num)
# n = len(n1)
# sum = 0
# for i in n1:
#     sum += int(i) ** n
# if sum == num:
#     print(num,"Armstrong number")
# else:
#     print(num,"Not an Armstrong number")
def is_armstrong(n):
    n1 = str(n)
    digit = len(n1)
    sum = 0
    for i in n1:
        sum += int(i) ** digit
    return sum == n
num = 153
if is_armstrong(num):
    print("Armstrong")
else:
    print("not")


