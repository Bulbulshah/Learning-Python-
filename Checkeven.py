count = 0
with open ("numbers.txt" , "r") as f:
    data = f.read()
    nums = data.split(" , ")
    for num in nums:
        if(int(num) % 2 == 0):
            count += 1

    print(" Count of Even Numbers Are " , count)


n = int(input (" Enter any number"))
fact = 1
for i in range(1 , n+1):
    fact *= i

print(fact)