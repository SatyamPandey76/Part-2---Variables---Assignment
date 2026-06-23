# You can CHANGE what's inside the locker anytime!
score = 0
print(score)    # 0

score = 10      # old value is GONE, replaced by 10
print(score)    # 10

score = score + 5   # take current value, add 5, store back
print(score)        # 15

# Shortcut for above 👇
score += 5      # same as score = score + 5
score -= 3      # same as score = score - 3
score *= 2      # same as score = score * 2
score /= 2      # same as score = score / 2
print(score)    # 17.0