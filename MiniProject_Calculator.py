print(" // Scientific Calculator // ")
print(" " )
Num1 = float(input(" Enter your first number: "))
Num2 = float(input(" Enter your second number: "))
Op = input(" ' + ' , ' - ' , ' * ' , ' / ' , ' % ' , '**'  : ")

if Op == " + " :
    print(" The Addition of the two numbers is: ", Num1 + Num2)
elif Op == " - " :
    print(" The Subtraction of the two numbers is: ", Num1 - Num2)
elif Op == " * " :
    print(" The Multiplication of the two numbers is: ", Num1 * Num2)
elif Op == " / " :
    print(" The Division of the two numbers is: ", Num1 / Num2)
elif Op == " % " :
    print(" The Modulus of the two numbers is: ", Num1 % Num2)
elif Op == "**" :
    print(" The Exponentiation of the two numbers is: ", Num1 ** Num2)
else:
    print(" Invalid operator! Please enter a valid operator.")