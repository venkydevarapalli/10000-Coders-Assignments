
# Assignment 02: Python Loop Practice
# Topics: For Loops, Range, Conditional Statements, Modulus Operator

# Task 1: Print all factors of a given number

def factors(n):
    print("Factors of n:")
    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")
    print()


# Task 2: Count even numbers in the given range

def count_of_even(n, m):
    if n > m:
        return "Invalid Inputs"
    else:
        count = 0
        for i in range(n, m + 1):
            if i % 2 == 0:
                count += 1
        print("Even numbers count:", count)


# Task 3: Print all odd numbers from 1 to n

def odd_numbers(n):
    if n < 0:
        return "Invalid Inputs"
    else:
        print("Odd Numbers:")
        for i in range(1, n + 1):
            if i % 2 != 0:
                print(i, end=" ")
        print()


# Task 4: Count numbers divisible by 2 and 3 in a given range

def count_divisible(n, m):
    if n > m:
        return "Invalid Inputs"
    else:
        count_2 = 0
        count_3 = 0

        for i in range(n, m + 1):
            if i % 2 == 0:
                count_2 += 1

            if i % 3 == 0:
                count_3 += 1

        print("Integers count divisible by 2:", count_2)
        print("Integers count divisible by 3:", count_3)


# Test Cases

if __name__ == "__main__":

    print("TASK 1: Factors")
    factors(15)
    print()

    print("TASK 2: Count Even Numbers")
    count_of_even(1, 10)
    print()

    print("TASK 3: Odd Numbers")
    odd_numbers(10)
    print()

    print("TASK 4: Count Divisible by 2 and 3")
    count_divisible(1, 10)
