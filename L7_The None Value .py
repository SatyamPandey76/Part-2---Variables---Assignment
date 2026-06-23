# None = intentionally empty locker
# Like an empty box that EXISTS but has nothing inside

result = None        # I know I'll need this later, not ready yet

if result is None:
    print("No value yet!")    # No value yet!

result = 42
if result is None:
    print("No value yet!")
else:
    print("Got it:", result)  # Got it: 42

# ⚠️ None is NOT:
# → 0 (zero is a value!)
# → "" (empty string is a value!)
# → False (False is a value!)
# None means NOTHING EXISTS here 🕳️