def hash_function(obj):
    obj = str(obj)
    n = len(obj)
    temp1 = sum(ord(obj[i]) * ord(obj[~i]) for i in range(n // 2))
    if n % 2 != 0:
        temp1 += ord(obj[n // 2])
    temp2 = sum(ord(char) * (i + 1) * (-1+(-i))  for i, char in enumerate(obj))
    return (temp1 * temp2) % 123456791


print(hash_function('python'))
print(hash_function(12345))
