# Num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 25 , 25 , 55 , 25]
# for val in Num:
#     print(val)


Num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 25, 25, 55, 25)

X = 25
idx = 0

for val in Num:
    if val == X:
        print("Number found at idx:", idx)
    idx += 1

