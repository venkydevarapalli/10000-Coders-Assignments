
# Assignment: Conditional Logic Practice in Python
# Objective: Practice if, elif, else and Boolean logic


# 1. Tax Bracket Calculator

def tax_bracket(income: float) -> str:
    if income < 30000:
        return "Low"
    elif 30000 <= income < 100000:
        return "Middle"
    elif income >= 100000:
        return "High"
    else:
        return "Invalid"


# 2. Loan Eligibility

def eligible_for_loan(age: int, credit_score: int, debt_to_income: float) -> bool:
    if age >= 21 and credit_score >= 650 and debt_to_income < 0.4:
        return True
    else:
        return False


# 3. Discount Determination

def apply_discount(purchase_total: float, is_member: bool) -> float:
    if is_member and purchase_total > 200:
        purchase_total *= 0.8
        return purchase_total
    elif (not is_member) and purchase_total > 200:
        purchase_total *= 0.9
        return purchase_total
    elif is_member and purchase_total <= 200:
        purchase_total *= 0.95
        return purchase_total
    else:
        return purchase_total


# 4. Temperature Advisory

def weather_advice(temp_c: float) -> str:
    if temp_c <= 0:
        return "Wear a coat"
    elif 0 < temp_c <= 15:
        return "Light jacket"
    elif 15 < temp_c <= 25:
        return "T-shirt"
    else:
        return "Stay hydrated"


# 5. Password Strength Checker

def password_strength(pwd: str) -> str:
    upper = False
    lower = False
    digit = False
    special = False

    for ch in pwd:
        if ch.isupper():
            upper = True
        elif ch.islower():
            lower = True
        elif ch.isdigit():
            digit = True
        elif ch in "!@#$%^&*":
            special = True
        else:
            pass

    strength = upper + lower + digit + special

    if len(pwd) >= 12 and strength == 4:
        return "Strong"
    elif len(pwd) >= 8 and strength >= 3:
        return "Medium"
    else:
        return "Weak"


# Test Cases

if __name__ == "__main__":

    print("1. TAX BRACKET CALCULATOR")
    print(tax_bracket(25000))      # Low
    print(tax_bracket(50000))      # Middle
    print(tax_bracket(100000))     # High

    print("\n2. LOAN ELIGIBILITY")
    print(eligible_for_loan(25, 700, 0.3))  # True
    print(eligible_for_loan(20, 700, 0.3))  # False
    print(eligible_for_loan(25, 600, 0.3))  # False
    print(eligible_for_loan(25, 700, 0.5))  # False

    print("\n3. DISCOUNT DETERMINATION")
    print(apply_discount(300, True))   # 240.0
    print(apply_discount(300, False))  # 270.0
    print(apply_discount(100, True))   # 95.0
    print(apply_discount(100, False))  # 100
    print(apply_discount(200, True))   # 190.0

    print("\n4. TEMPERATURE ADVISORY")
    print(weather_advice(-5))   # Wear a coat
    print(weather_advice(0))    # Wear a coat
    print(weather_advice(10))   # Light jacket
    print(weather_advice(20))   # T-shirt
    print(weather_advice(30))   # Stay hydrated

    print("\n5. PASSWORD STRENGTH CHECKER")
    print(password_strength("Hello@123456"))  # Strong
    print(password_strength("Hello123"))      # Medium
    print(password_strength("hello123"))      # Weak
    print(password_strength("HELLO@123456"))  # Medium
