# 1-m
i = lambda x: x if x > 0 else 0
print(i(-1))


# 2-m
i = lambda x: x % 2 == 0
print(i(4))


# 3-m
i = lambda a, b: a if a > b else b
print(i(2,5))


# 4-m
i = lambda x: "Musbat" if x > 0 else "Manfiy"
print(i(10))


# 5-m
i = lambda x: x * 2 if x > 10 else x
print(i(8))


# 6-m
i = lambda x: x / 2 if x % 2 == 0 else x * 3
print(i(6))


# 7-m
f = lambda a, b: a if a < b else b
print(f(7, 3))


# 8-m
f = lambda x: "OK" if x % 5 == 0 else "NO"
print(f(10))


# 9-m
f = lambda x: 100 if x > 100 else x
print(f(150))


# 10-m
f = lambda x: -x if x < 0 else x
print(f(-9))



