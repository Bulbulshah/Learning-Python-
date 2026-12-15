print("Print all Odd numbers from 1 - 20 using while loop")

j = 1
while j <= 20:
    if j % 2 != 0:
        print(j)
    j += 1
print(" Print the table of 57")
for i in range(57, 571, 57):
    print(i)

# 2nd Question

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

for i in range(1, 1000):
    if i % num1 == 0 and i % num2 == 0:
        print("LCM is:", i)
        break
else:
    print("Number not found")

