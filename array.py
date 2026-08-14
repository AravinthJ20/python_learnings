a=[]
print("Enter 10 numbers:")
for i in range(10):
    number=int(input("Enter the number"+str(i+1)))
    a.append(number)
print(a)

sum=0
for i in a:
    sum=sum+i
print(sum)
