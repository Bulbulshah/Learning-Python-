
# this is First Question of creating Bulitin Fumctions


cities = [ " Karachi " , " Lahore " , " Islamabad " , " Gilgit " , " peshaawar"]
movies = ["Super Hero", "Roy", "Captain America", "Vagabond"]
def list_length(list):
    print(" the length of list is " , len(list))

list_length( movies)
list_length(cities)



#this is First Question of creating Bulitin Fumctions

movies = ["Super Hero", "Roy", "Captain America", "Vagabond"]
def elements_list(list):
    for item in list:
        print(item, end="  ")

elements_list(movies)
elements_list(cities)

#WAF to find the factorial of n

print(" ")

def calcu_fact(n):
    fact = 1
    for i in range(1 , n+1):
        fact *= i

    print (fact)

calcu_fact(5)

# Covert USDT to PKR

def Converter(Usdt):
    PKR = Usdt * 275
    print (Usdt , " USDT = " ,  PKR , " PKR")

Converter(5)