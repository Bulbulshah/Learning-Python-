def check_odd_even(num):
    if num % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

n = int(input("Enter a number: "))
check_odd_even(n)

# Question 2
def count_vowels(text):
    count = 0

    for ch in text:
        if ch.lower() in "aeiou":
            count += 1

    return count

s = input("Enter a string: ")
print("Number of vowels:", count_vowels(s))


