a=int(input("Enter a number: "))

Sum=0

for i in range(a,0):
    Sum+=i

print("Sum up to " +str(a)+" is: "+str(Sum))




if a%2==0:
    print("Number is even")
elif a%2!=0:
    print("Number is odd")



b=int(input("Enter another number: "))
c=int(input("Enter a third number: "))


avg=float(a+b+c)/3

print("Average: " + str(avg))

if a>b:
    print("A is largest")
elif a==b:
    print("A and B are equal")
else: 
    print("B is largest")











radius = float(input("Enter the radius of the circle: "))
pi=3.1415
area = pi*pow(radius,2)

if area>100:
    print("Area is huge!\nArea: "+str(area))
else:
    print("Area: "+ str(area))