s=input("enter string:")
a=e=i=o=u=0
for ch in s.lower():
    if ch == "a":
        a=a+1
    elif ch =="e":
        e=e+1
    elif ch =="i":
        i=i+1
    elif ch =="o":
        o=o+1
    elif ch =="u":
        u=u+1

print("number of a:",a)
print("number of e:",e)
print("number of i:",i)
print("number of o:",o)
print("number of u:",u)