# Question 1: Create a list of your favorite movies and print it out.
Movies  =[]
Mov1 = input(" Enter your first favorite movie: ")
Mov2 = input(" Enter your 2nd favorite movie: ")
Mov3 = input(" Enter your 3rd favorite movie: ")

Movies.append(Mov1)
Movies.append(Mov2)
Movies.append(Mov3)

print(" Your favorite movies are: " , Movies)

#Question 2: Palindrome check
list1 = [1, 2 , 2 ,1 , 5]
print("The list is: ", list1)
copy_list1 = list1.copy()
copy_list1.reverse()
if(list1 == copy_list1):
    print("The list is a palindrome")
else:
    print("The list is not a palindrome")