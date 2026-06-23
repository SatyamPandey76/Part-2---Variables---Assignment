# Assign SAME value to multiple variables
a = b = c = 0
print(a, b, c)    # 0 0 0

# Assign DIFFERENT values in ONE line
x, y, z = 1, 2, 3
print(x, y, z)    # 1 2 3

# ⚠️ Count must match!
p, q = 1, 2, 3    # ❌ CRASH! 2 lockers, 3 values

# 🌟 The Famous SWAP trick
a = 5
b = 10
a, b = b, a       # swap in ONE line!
print(a, b)       # 10 5

# In most languages you need a temp variable 😩
# temp = a
# a = b
# b = temp
# Python does it in ONE line! 😎