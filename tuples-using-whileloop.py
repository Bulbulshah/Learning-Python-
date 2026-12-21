# Q5. Search for a number x in this tuple using a loop.
# (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

Movies  = ( " Breaking Bads " , " Game of thrones " , " Spider man" , " Iron man"  , " Vagabond")
X = " Spider man"

i = 0
while i < (len(Movies)):
    if ( Movies[i] == X):
        print(" Found At index: " , i)
    else:
        print(" Finding.....")
    i += 1

Numbers = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 25 , 25 , 55 , 25)
X = 25
idx = 0
while idx < (len(Numbers)):
    if(Numbers[idx]== X):
        print("Number Found at INDEX : " , idx)
    else:
        print(" Still Finding.....")
    idx += 1
