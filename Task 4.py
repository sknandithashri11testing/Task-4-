1.Write the below python query without any forbidden you have been given python list [10,501,22,37,100,999,87,351] your task is to create two list one which have all the even numbers and another lit which will have all the ODD numbers in it ?


numbers = [10, 501, 22, 37, 100, 999, 87, 351]

even_numbers = []
odd_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)

2.Given a Python list [10,501,22,37,100,999,87,351] your task is to count all the Prime Numbers and create a new python List which will contain all the prime Numbers in it ?


numbers = [10, 501, 22, 37, 100, 999, 87, 351]

prime_list = []

for num in numbers:
    if num > 1:
        is_prime = True
        i = 2
        while i < num:
            if num % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            prime_list.append(num)

print("Prime numbers:", prime_list)
print("Count:", len(prime_list))


3. Given a python list [ 10,501,22,37,100,999,87,351] Find out how many number are thee in the given python list which are happy numbers

numbers = [10, 501, 22, 37, 100, 999, 87, 351]

def is_happy(num):
    seen = []

    while num not in seen:
        seen.append(num)
        total = 0
        n = num

        while n > 0:
            digit = n % 10
            total += digit * digit
            n = n // 10

        if total == 1:
            return True

        num = total

    return False


happy_list = []

for n in numbers:
    if is_happy(n):
        happy_list.append(n)

print("Happy numbers:", happy_list)
print("Count:", len(happy_list))

4.Write a python program to find the sum of all the first and last digit of an integer ?

num = int(input("Enter a number: "))

# Find last digit
last = num % 10

# Find first digit
first = num
while first >= 10:
    first = first // 10

# Sum of first and last digit
result = first + last

print("Sum of first and last digit:", result)

5.How can i use python to find all the ways to make Rs - 10 , using Rs - 2, Rs - 5 and RS 10 coins ?


total = 10

print("Ways to make Rs 10:\n")

for c10 in range(0, total//10 + 1):      # number of 10-rupee coins
    for c5 in range(0, total//5 + 1):    # number of 5-rupee coins
        for c2 in range(0, total//2 + 1):# number of 2-rupee coins

            if c10*10 + c5*5 + c2*2 == total:
                print("10s =", c10, ", 5s =", c5, ", 2s =", c2)


6.you have been given three list . your task is to find the duplicates in the three lists .Write a python program for the same .you can use your own python lists?

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 6, 7]
list3 = [4, 8, 3, 9]

duplicates = []

for num in list1:
    if num in list2 and num in list3:
        if num not in duplicates:
            duplicates.append(num)

print("Duplicates in all three lists:", duplicates)


7.Write a python program to find the first non - repeating elements in a given list of integers

numbers = [4, 5, 1, 2, 0, 4, 1, 5, 2]

first_non_repeating = None

for num in numbers:
    count = 0
    for n in numbers:
        if n == num:
            count += 1
    if count == 1:
        first_non_repeating = num
        break

print("First non-repeating element:", first_non_repeating)

8.Write a python program to find the minimum element in a rated and sorted list?

# Example of a sorted list
numbers = [1, 3, 5, 7, 9, 10]

# Since the list is sorted in ascending order, the first element is the minimum
minimum = numbers[0]

print("Minimum element in the sorted list is:", minimum)


