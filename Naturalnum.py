# SUM OF N NATURAL NUMBERS 
def calcu_sum(n):
    if( n == 0):
        return 0
    
    return calcu_sum(n - 1) + n 

sum = calcu_sum( 5)
print ( sum )