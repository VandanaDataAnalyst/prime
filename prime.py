user=int(input("enter a number : "))
for i in range(2,user):
    if user % i==0 :
        print("it is not a prime",user)
    else:
        print("it is prime number",user) 