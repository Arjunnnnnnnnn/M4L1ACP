def square(a, b):
    sq=[n**2 for n in range(a,b+1)]
    even=[n for n in sq if n%2==0]
    odd=[n for n in sq if n%2!=0]
    print(f"Range        : {a} to {b}")
    print(f"All Squares  : {sq}")
    print(f"Even Squares : {even}")
    print(f"Odd Squares  : {odd}")

a=int(input("Enter start of range: "))
b=int(input("Enter end of range  : "))
square(a,b)