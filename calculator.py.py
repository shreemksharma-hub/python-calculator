print("hello github")
print("calculator")
print("1.addition")
print("2.subsraction")
print("3.multiplication")
print("4.divide")
n=int(input("which oppperation would you like to use type 1,2,3,4."))
if n>4 :
    print("sorry,this answer was not in the opption")
else:
    n1=int(input("enterthe first number"))
    n3=int(input("enterthe second number"))
if n==1 :
    print(n1+n3)
elif n==2 :
    if n1<n3 :
        print(n3-n1)
    else :
        print(n1-n3)
elif n==3:
    print(n1*n3)
elif n==4 :
    if n1<n3 :
        print(n3/n1)
    else :
        print(n1/n3)

    
