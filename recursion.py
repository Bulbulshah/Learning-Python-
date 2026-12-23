def show(n):
    if( n == -1): #=>>>>> Base Case
        return 
    print (n)
    show ( n - 1)

show ( 6)

# Finding Factorial through Recursion 

def fact(n):
    if(n == 1 or n == 0):
        return 1
    else:
        return fact(n-1) * n

print (fact(5))

