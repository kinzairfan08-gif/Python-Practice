print("\tGrade Calculator!\n")

name = input("Enter student name: ")
total = 0
print("\n")
for i in range (0,3):
    num=int(input(f"Enter your marks in subject {i+1}: "))
    total += num

print(f"\nStudent Name: {name}")
print(f"Total: {total}")
avg=total/3
print(f"Average: {avg:.2f}")

if avg>=80:
     print("\nGrade: A")
elif avg>=70:
     print("\nGrade: B")
elif avg>=60:
     print("\nGrade: C")
elif avg>=50:
     print("\nGrade: D")
else:
     print("\nGrade: F")

if avg>= 50:
     print("Pass!")
elif avg< 50:
     print("Fail!")

