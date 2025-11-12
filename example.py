def is_even(num):
    # Logic bug: uses OR instead of AND
    if num % 2 == 0 or num == 0:
        return True
    else:
        return False

for i in range(5):
    print(i, "is even?", is_even(i))
