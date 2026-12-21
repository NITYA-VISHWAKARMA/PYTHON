s = set()
s.add(20)
s.add(20.0)
s.add('20') #length of s after these operations
print(len(s))

# A Python set stores only unique values.
# - 20 → integer
# - 20.0 → float, but it is equal to 20 in Python, so the set treats them as the same value.
# - '20' → string, which is different from both.