# Module 2: Comparison Operators - Exercises
#
# Operators covered: ==  !=  >  <  >=  <=   (and chained comparisons like 1 < x < 10)
#
# Rules:
# 1. For "predict" exercises, write your predictions as comments BEFORE you run anything.
#    Then run the code and compare.
# 2. Don't open Module2_Comparison_Solutions.py until you've tried every exercise.
# 3. When you're done, ask Claude to "grade Module 2".
#
# Pass mark: 8/10 correct, including at least 2 of the 3 Level 3 exercises.
# Tip: each "# %%" line starts a cell. In VS Code, click "Run Cell" above it to run just that part.


# ============================================================
# LEVEL 1: MILD
# ============================================================

# %%
# Exercise 1: The six operators
# Predict True or False for each line, then run it.

print(5 == 5.0) #True
print(5 != "5") #True
print(10 > 3) #True
print(3 >= 3) #True
print(2 <= 1) #False
print("5" == 5) #False
print(True == 1) #True
print(None == 0) #False


# %%
# Exercise 2: Comparisons produce booleans
# 1. Create age = 20.
# 2. Create is_adult that stores the result of checking whether age is 18 or more.
# 3. Print is_adult and its type.
# 4. Predict, then print: is_adult + (age < 30)
#    What does the result tell you? (Hint: Module 1, Exercise 3.)

# Your code:

age = 20
is_adult = age >= 18
print(is_adult, type(is_adult))   # True <class 'bool'>
print(is_adult + (age < 30))   #2

# %%
# Exercise 3: Write the comparisons
# temperature = 22
# Write ONE comparison for each question and print the result:
# 1. Is the temperature exactly 22?
# 2. Is it NOT 30?
# 3. Is it at least 20?
# 4. Is it below 25?
# 5. Is it above 22?   (predict this one carefully)

temperature = 22

# Your code:
print(temperature == 22) #True
print(temperature != 30) #True
print(temperature >= 20) #True
print(temperature < 25) #True
print(temperature > 22) #False

# ============================================================
# LEVEL 2: INTERMEDIATE
# ============================================================

# %%
# Exercise 4: Chained comparisons
# Python lets you chain comparisons: a < b < c means (a < b) and (b < c).
# Predict, then run. The last three are traps.

x = 15

print(10 < x < 20) #True
print(0 <= x <= 10) #False
print(5 == 5 == 5) #True
print(10 < x > 12) #True
print(1 < 2 > 3) #False
print(3 < 5 == True) #False

# Then: write ONE chained comparison that checks whether x is between 1 and 100,
# including both 1 and 100.
print(1 <= x <= 100)

# %%
# Exercise 5: Comparing strings
# Strings are compared character by character, using each character's code.
# Uppercase letters come BEFORE lowercase letters, and digits come before both.
# Predict, then run.

print("apple" < "banana") #True
print("Apple" < "apple") #True
print("Zebra" < "apple") #True
print("abc" < "abcd") #True
print("cat" == "Cat") #False
print("10" < "9") #True

# Then: explain in one sentence why "10" < "9" gives the result it does.
# Then: write a comparison that checks whether 10 < 9 as NUMBERS, starting from the strings.

# My explanation:
#Both "10" and "9" are strings
print(int("10") < int("9")) #False, comparied as ints

# %%
# Exercise 6: Float precision
# Predict, then run.

print(0.1 + 0.2 == 0.3) #False
print(0.1 + 0.2) #0.30000000000000004

# Then: write TWO different ways to correctly check that 0.1 + 0.2 equals 0.3.
# Hint 1: round()
# Hint 2: import math, then look up math.isclose()

# Your code:
import math
print(round(0.1+0.2, 2) == 0.3)
print(math.isclose(0.1+0.2, 0.3))


# %%
# Exercise 7: The input() trap
# Values from input() are always strings. Pretend these came from input():

age_a = "17"
age_b = "9"

# 1. A teammate wrote: is_adult = age_a >= "18"
#    Predict the result for age_a AND for age_b. Which one is wrong, and why?
# 2. Write a correct version that works for both.

# My predictions:
#Both are wrong because the varables are string being compaired to int, which is not possible. 

# Your code:
print(int(age_a) >= 18)
print(int(age_b) >= 18)


# ============================================================
# LEVEL 3: ADVANCED
# ============================================================

# %%
# Exercise 8: Comparing collections
# Predict, then run.

print([1, 2, 3] == [1, 2, 3]) #True
print([1, 2, 3] == [3, 2, 1]) #False
print([1, 2] < [1, 3]) #True
print((1, 2, 3) < (1, 2)) #False
print({"a": 1, "b": 2} == {"b": 2, "a": 1}) #True
print([1, 2] == (1, 2)) #False

# Then explain: why does order matter for lists but not for dictionaries?

# My explanation:
#unlike list dictionaries has the key to determine its values. 

# %%
# Exercise 9: Trick round
# Predict ALL of these before running anything.

print(1 == 1.0) #True
print(True > False) #True
print(None == None) #True
print(0 == False) #True
print("" == False) #False
print([] == False) #False 
print(2 < 3 < 1) #False
print(max("apple", "Banana")) #apple

# Then explain: bool("") is False, so why is "" == False also False?


# %%
# Exercise 10: Exam result checker (challenge)
# A grading system receives this raw text:

raw = "  87 / 100 "

# 1. Clean and split raw into score and max_score, both as int.
# 2. Create percentage = score / max_score * 100
# 3. Create these booleans using comparison operators:
#    - is_valid: score is between 0 and max_score, inclusive (use ONE chained comparison)
#    - passed: percentage is 50 or more
#    - distinction: percentage is 85 or more
#    - above_average: percentage is higher than the class average of 72.5
#    - is_perfect: score equals max_score
# 4. A teammate checked passing like this:
#        passed = raw.split("/")[0].strip() >= "50"
#    It works for 87. Find a score where it gives the WRONG answer, and explain why.
# 5. Print one summary line with an f-string, e.g.:
#    Score: 87/100 (87.0%) | Valid: True | Passed: True | Distinction: True | ...

# Your code:
score, max_score = raw.strip().split("/")

score = int(score)
max_score = int(max_score)

percentage = (score / max_score) * 100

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
