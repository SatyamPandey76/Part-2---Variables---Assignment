# ❌ Mistake 1: Using variable before creating it
print(score)      # CRASH! score doesn't exist yet
score = 10        # too late!

# ❌ Mistake 2: Typo in variable name
student_name = "Alice"
print(student_Name)   # CRASH! capital N is different variable

# ❌ Mistake 3: = vs ==
age = 20          # ✅ assignment (put 20 in age)
age == 20         # this just CHECKS, doesn't store anything!

# ❌ Mistake 4: Overwriting by accident
name = "Alice"
name = "Bob"      # Alice is GONE forever! 
print(name)       # Bob