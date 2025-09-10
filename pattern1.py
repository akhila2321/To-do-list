n = 4
for i in range(1,n+1):
    print("* " * i)
# n = 4
# for i in range(1,n+1):
#     a = (" "  * (n - i))
#     b = a + i * "*"
#     print(b)

n = 4
for i in range(1,n+1):
    space = 2 *  (n-i)
    stars = i
    rows = (" ") * space + ("* ")* stars 
    print(rows)

n = 3
for i in range(1,n+1):
    space = 2 *  (n-i)
    stars = i
    rows = (" ") * space + ("* ")* stars 
    print(rows)

n = 4
for i in range(1,n+1):
    space = 4 *  (n-i)
    stars = i
    rows = ("* ") * stars + (" ") * space + ("* ")* stars 
    print(rows)
n = 4
for i in range(1,n+1):
    space = 2 *  (n-i)
    stars = 2 *i -1
    rows = (" ") * space + ("* ")* stars 
    print(rows)

#diamond
    n = 4
for i in range(1,n+1):
    space =  (n-i)
    stars = i
    rows = (" ") * space + ("* ")* stars 
    print(rows)
for i in range(1,n):
    star = (n-i)
    space = i
    row = (" ") * space + ("* ")*star
    print(row)

