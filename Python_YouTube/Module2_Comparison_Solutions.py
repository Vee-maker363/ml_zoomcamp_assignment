# Module 2: Comparison Operators - SolutionsT
# Only open this after you've tried every exercise yourself.


# %%
# Exercise 1
# == compares VALUES, so 5 and 5.0 are equal even though one is int and one is float.
# A string never equals a number, and None only equals None.

print(5 == 5.0)     # True: same value
print(5 != "5")     # True: int vs str, never equal
print(10 > 3)       # True
print(3 >= 3)       # True: "greater than OR equal"
print(2 <= 1)       # False
print("5" == 5)     # False: str vs int
print(True == 1)    # True: True is 1 (Module 1)
print(None == 0)    # False: None is not zero


# %%
# Exercise 2
# Every comparison returns a bool, so you can store it in a variable.
# is_adult + (age < 30) = True + True = 2: BOTH conditions are true.

age = 20
is_adult = age >= 18
print(is_adult, type(is_adult))   # True <class 'bool'>
print(is_adult + (age < 30))   


# %%
# Exercise 3
# 22 > 22 is False: "above" does not include the number itself. Use >= for that.

temperature = 22
print(temperature == 22)   # True
print(temperature != 30)   # True
print(temperature >= 20)   # True
print(temperature < 25)    # True
print(temperature > 22)    # False


# %%
# Exercise 4
# a < b < c is shorthand for (a < b) and (b < c). Each operator compares its
# two NEIGHBOURS only. That's why the last three look odd:
#   10 < x > 12    means (10 < x) and (x > 12)       -> True and True  -> True
#   1 < 2 > 3      means (1 < 2) and (2 > 3)         -> True and False -> False
#   3 < 5 == True  means (3 < 5) and (5 == True)     -> True and False -> False
#                  (5 == True is False, because True is 1, not 5)

x = 15
print(10 < x < 20)     # True
print(0 <= x <= 10)    # False
print(5 == 5 == 5)     # True
print(10 < x > 12)     # True
print(1 < 2 > 3)       # False
print(3 < 5 == True)   # False

print(1 <= x <= 100)   # True: between 1 and 100, inclusive


# %%
# Exercise 5
# Strings compare character by character, left to right, and stop at the first difference.
# "10" < "9": the first characters are "1" and "9", and "1" comes first, so it's True.
# The rest of the string is never looked at. That's why numbers stored as text sort wrongly.

print("apple" < "banana")   # True: "a" before "b"
print("Apple" < "apple")    # True: uppercase "A" before lowercase "a"
print("Zebra" < "apple")    # True: ALL uppercase letters come before lowercase ones
print("abc" < "abcd")       # True: a shorter prefix comes first
print("cat" == "Cat")       # False: case matters
print("10" < "9")           # True: "1" < "9"

print(int("10") < int("9"))  # False: compared as numbers


# %%
# Exercise 6
# Computers store decimals in binary, and 0.1 can't be stored exactly,
# so 0.1 + 0.2 is actually 0.30000000000000004. Never use == on float results.

import math

print(0.1 + 0.2 == 0.3)              # False
print(0.1 + 0.2)                     # 0.30000000000000004

print(round(0.1 + 0.2, 2) == 0.3)    # True: way 1
print(math.isclose(0.1 + 0.2, 0.3))  # True: way 2, the recommended one


# %%
# Exercise 7
# "17" >= "18" is False, which looks right, but only by luck.
# "9" >= "18" is True: "9" comes after "1", so the string comparison says
# a 9-year-old is an adult. Convert to int before comparing numbers.

age_a = "17"
age_b = "9"

print(age_a >= "18")   # False: correct by luck
print(age_b >= "18")   # True: WRONG

print(int(age_a) >= 18)   # False
print(int(age_b) >= 18)   # False


# %%
# Exercise 8
# Lists and tuples compare item by item, in order, like strings do.
# (1, 2, 3) < (1, 2) is False: the first two items tie, and the longer one is bigger.
# Dictionaries are looked up by KEY, not position, so the order you write them in doesn't matter.
# A list never equals a tuple, even with the same items: they're different types.

print([1, 2, 3] == [1, 2, 3])                 # True
print([1, 2, 3] == [3, 2, 1])                 # False: order matters
print([1, 2] < [1, 3])                        # True: 2 < 3 decides it
print((1, 2, 3) < (1, 2))                     # False
print({"a": 1, "b": 2} == {"b": 2, "a": 1})   # True
print([1, 2] == (1, 2))                       # False: list vs tuple


# %%
# Exercise 9
# The key difference: bool(x) asks "is x truthy?", but x == False asks
# "is x the SAME VALUE as False?". False is the number 0.
# 0 == False is True (both are zero), but "" and [] are not numbers, so they're not equal to 0.
# max("apple", "Banana") is "apple", because lowercase letters come AFTER uppercase.

print(1 == 1.0)                # True
print(True > False)            # True: 1 > 0
print(None == None)            # True
print(0 == False)              # True
print("" == False)             # False
print([] == False)             # False
print(2 < 3 < 1)               # False: (2 < 3) and (3 < 1)
print(max("apple", "Banana"))  # apple


# %%
# Exercise 10
# The teammate's bug: comparing TEXT, so it compares the first character only.
# "100" >= "50" is False because "1" < "5", so a perfect score "fails".
# "9" >= "50" is True because "9" > "5", so a score of 9 "passes".

raw = "  87 / 100 "

score_text, max_text = raw.strip().split("/")
score = int(score_text)        # int() ignores the spaces around " 87 "
max_score = int(max_text)

percentage = score / max_score * 100

is_valid = 0 <= score <= max_score
passed = percentage >= 50
distinction = percentage >= 85
above_average = percentage > 72.5
is_perfect = score == max_score

print("100" >= "50")   # False: the bug, a perfect score fails
print("9" >= "50")     # True: the bug, a score of 9 passes

print(f"Score: {score}/{max_score} ({percentage}%) | Valid: {is_valid} | "
      f"Passed: {passed} | Distinction: {distinction} | "
      f"Above avg: {above_average} | Perfect: {is_perfect}")
