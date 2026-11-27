n=int(input("Enter the no.of values:"))
positive=[]
negative=[]
zero=0
for i in range(n):
    num=int(input("Enter the number:"))
    if num>0:
        positive.append(num)
    elif num<0:
        negative.append(num)
    else:
        zero+=1
print("Positive number :",positive)
print("negative Number :",negative)
print("Zero :",zero)
