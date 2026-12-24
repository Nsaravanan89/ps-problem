n = int(input("Enter a number: "))
a = ""
for i in range(1,n+1):
    for j in range(0,n-i):
      a = a+"  "
    for z in range(0,i):
        a = a+"* "
    print(a)
    a = ""
for i in range(1,n):
    for j in range(0,i):
      a = a+"  "
    for z in range(0,n-i):
        a = a+"* "
    print(a)
    a = ""