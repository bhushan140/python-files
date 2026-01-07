values = [2,2,2,3,4,2]
for v in values[:]:
    if v == 2:
        values.remove(v)
print(values)