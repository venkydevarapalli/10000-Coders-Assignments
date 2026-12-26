
# Assignment: Python While Loop Practice
# All iterations are performed using while loops.


# Task 1: Find two-digit numbers satisfying
# n == 2 * (sum of its digits) * 3

def two_digit_numbers():
    print("Task 1: Two-digit numbers")

    i = 10
    while i < 100:
        temp = i
        digit_sum = 0

        while temp > 0:
            digit = temp % 10
            digit_sum += digit
            temp //= 10

        if i == 2 * digit_sum * 3:
            print(i)

        i += 1


# Task 2: Find three-digit numbers whose digits
# are in strictly increasing order

def increasing_digits():
    print("\nTask 2: Numbers with increasing digits")

    i = 100
    while i < 1000:
        a = i // 100
        b = (i // 10) % 10
        c = i % 10

        if a < b < c:
            print(i)

        i += 1


# Task 3: Find the smallest positive integer
# whose reversed digits equal 4 * n

def smallest_positive():
    print("\nTask 3: Smallest positive integer")

    i = 1

    while True:
        temp = i
        rev = 0

        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp //= 10

        if rev == 4 * i:
            print(i)
            break

        i += 1


# Task 4: Check whether a number is a Harshad number

def harshad_number(n):
    if n <= 0:
        return "Invalid"

    temp = n
    digit_sum = 0

    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        temp //= 10

    if n % digit_sum == 0:
        return "Harshad Number"
    else:
        return "Not a Harshad Number"


# Task 5: Find ordered pairs satisfying
# a + b == a * b

def ordered_pairs():
    print("\nTask 5: Ordered pairs")

    a = 1

    while a <= 100:
        b = 1

        while b <= 100:
            if a + b == a * b:
                print((a, b))

            b += 1

        a += 1


# Main execution

if __name__ == "__main__":

    two_digit_numbers()

    increasing_digits()

    smallest_positive()

    print("\nTask 4: Harshad Number Check")
    print("18:", harshad_number(18))
    print("19:", harshad_number(19))

    ordered_pairs()
