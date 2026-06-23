# ==========================================
# SATYAM'S PYTHON ERROR LOG - DAY 1
# ==========================================

# ------------------------------------------
# ERROR #1: FORGETTING QUOTES AROUND TEXT
# ------------------------------------------

# WRONG
# name = Satyam Pandey
# city = Atarra

# ERROR:
# Python thinks Satyam, Pandey, and Atarra
# are variable names.

# CORRECT
name = "Satyam Pandey"
city = "Atarra"


# ------------------------------------------
# ERROR #2: MISSING COMMAS IN print()
# ------------------------------------------

# WRONG
# print(name,"\n"age,"\n"city)

# ERROR:
# Missing commas between arguments.

# CORRECT
print(name, "\n", city)


# ------------------------------------------
# ERROR #3: BOOLEAN AS STRING
# ------------------------------------------

# WRONG
# driving_license = "True"

# ERROR:
# This is a string, not a boolean.

# CORRECT
driving_license = True


# ------------------------------------------
# ERROR #4: WRITING LARGE NUMBERS WITH COMMAS
# ------------------------------------------

# WRONG
# monthly_salary = 1,00,00,000

# ERROR:
# Python creates a tuple:
# (1, 0, 0, 0)

# CORRECT
monthly_salary = 10000000

# BETTER
monthly_salary = 10_000_000


# ------------------------------------------
# ERROR #5: CONFUSION ABOUT \n
# ------------------------------------------

# WRONG
# print("*" * 10,\n"*")

# ERROR:
# \n must be inside a string.

# CORRECT
print("*" * 10 + "\n" + "*")


# ------------------------------------------
# ERROR #6: CASE SENSITIVITY
# ------------------------------------------

# WRONG
# score = 100
# print(Score)

# ERROR:
# score and Score are different variables.

# CORRECT
score = 100
print(score)


# ------------------------------------------
# ERROR #7: VARIABLE NAMES
# ------------------------------------------

# WRONG
# 2score = 100
# student name = "Raj"
# class = "10th"

# ERRORS:
# Cannot start with a number
# Cannot contain spaces
# Cannot use Python keywords

# CORRECT
score = 100
student_name = "Raj"
student_class = "10th"


# ------------------------------------------
# ERROR #8: OVERUSING str()
# ------------------------------------------

# OBSERVATION:
# Sometimes you convert everything to strings.

# EXAMPLE
# print(name + "\n" + str(age))

# WORKS ✅

# BETTER
# Learn f-strings

# print(f"{name}\n{age}")


# ==========================================
# GOLDEN RULES
# ==========================================

# Text -> Quotes
# Numbers -> No Quotes
# True/False -> No Quotes

# Python is Case Sensitive

# score != Score
# name != Name

# Put commas between print() arguments

# \n must be inside quotes

# Use meaningful variable names

# Prefer f-strings when possible

# ==========================================
# MISTAKE COUNTER
# ==========================================

# Quotes around text        : ❌ Once
# Missing commas in print() : ❌ Once
# Boolean as string         : ❌ Once
# Large number commas       : ❌ Once
# \n syntax confusion       : ❌ Once
# Case sensitivity          : ❌ Fixed correctly
# Variable naming rules     : ❌ Fixed correctly

# Overall:
# Mostly syntax mistakes.
# Logic is generally correct.
# ==========================================